"""Zoom lens, 7 elements, 36 to 67.9 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (11.641, 7.009868),
    2: (6.066, 20.98209),
    3: (2.288, 38.84052),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 4.9318e-05, -3.2483e-09, 6.5242e-10),
    11: (0.0, -3.867e-05, 1.3024e-08, -2.2976e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.913, 2.42, 1.6727),  # 1
        (33.304, 2.2, None),
        (-17.608, 1.2, 1.80518),
        (-1401.806, 1.55, None),
        (86.311, 3.27, 1.57309),  # 5
        (-45.328, 0.15, None),
        (41.068, 3.29, 1.57135),
        (-18.837, 0.5, None),
        (0.0, d9, None),
        (0.0, 3.86, 1.57135),  # 10
        (-27.788, 0.15, None),
        (-71.058, 1.2, 1.741),
        (57.039, 5.8, None),
        (-10.218, 1.75, 1.734),
        (-21.143, d15, None),  # 15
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
