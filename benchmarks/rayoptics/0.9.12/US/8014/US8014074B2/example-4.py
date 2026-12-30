"""Viewfinder, 4 elements, 51.33 to 50.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.48, 2.32),
    2: (0.7, 4.1),
    3: (4.3, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.36836, -3.06435e-06, -2.36442e-07, 3.31369e-09, -1.11895e-11),
    8: (3.57007, -3.06375e-05, -4.74601e-07, 5.44906e-09, -2.15842e-11),
    10: (1.04379, -1.83099e-05, 1.89658e-07, -3.45695e-09, 5.85322e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, None),  # 1
        (0.0, 1.0, 1.58306),
        (0.0, 3.3, None),
        (0.0, 81.44, 1.51633),
        (0.0, 0.5, None),  # 5
        (-784.851, 1.89, 1.78472),
        (68.609, d7, None),
        (28.846, 5.0, 1.5247),
        (-35.502, d9, None),
        (19.087, 5.46, 1.5247),  # 10
        (-276.864, 2.34, None),
        (-52.358, 2.0, 1.57099),
        (15.896, 22.0, None),
        (0.0, 0.0, None),  # 14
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
