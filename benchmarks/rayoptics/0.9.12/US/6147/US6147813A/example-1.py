"""Camera lens, 3 elements, 24 to 45.12 mm, f/5.77 to 10.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (18.1643, 5.148377),
    2: (13.6239, 15.866161),
    3: (10.9392, 27.780609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.0, -0.000163732, 1.03219e-05, -1.70214e-07, -1.96464e-09),
    2: (10.219621, 0.000394513, 5.30096e-05, -8.48237e-07, 1.46276e-07),
    3: (-17.66172, 0.000222429, 4.08539e-05, 3.39004e-07, 1.35825e-07),
    4: (-0.13992, -5.94858e-05, 1.05096e-05, -4.8919e-07, 1.34211e-07),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-17.0045, 3.26454, 1.747509),  # 1
        (76.7339, 1.32593, None),
        (23.8927, 3.0, 1.487),
        (-6.99216, d4, None),
        (-11.8156, 1.0, 1.62),  # 5
        (-280.601, d6, None),  # 6
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
