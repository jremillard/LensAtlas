"""Zoom lens, 4 elements, 2 to 3.7 mm, f/3.09 to 4.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.098  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (3.703, 0.4, 0.320686),
    2: (1.996, 0.947, 0.3239379),
    3: (1.114, 1.505, 0.3044917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0085773, -0.0021267, 0.00029253, -2.4603e-05),
    2: (0.0, 0.00041716, 0.0038291, -0.0026764, 0.0),
    3: (0.0, -0.0063784, -0.0014167, -0.0042493, 0.003198),
    5: (0.0, 0.030068, 0.32197, -0.84844, 0.71957),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-169.079, 0.924, 1.522),  # 1
        (2.2, d2, None),
        (2.074, 1.6, 1.8042),
        (7.532, 1.45, 1.58463),
        (-10.154, 0.2, None),  # 5
        (0.0, d6, None),
        (0.0, 1.7, 1.5168),
        (0.0, d8, None),  # 8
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
