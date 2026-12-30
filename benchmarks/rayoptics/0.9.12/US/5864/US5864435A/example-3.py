"""Zoom lens, 7 elements, 29.02 to 53.91 mm, f/4.63 to 7.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (8.1, 9.731628),
    2: (2.94, 34.20918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.72537553, 0.00017611837, 1.6135279e-06, -3.9297525e-08, -1.4670743e-09),
    2: (0.0010682, 0.00047943595, 5.5145925e-06, 8.5799181e-08, -1.4859383e-09),
    9: (-0.10714855, 0.0001988496, 3.3184114e-06, -1.6104725e-08, 2.5033932e-10),
    10: (-0.00116715, 7.1462984e-05, 9.6859141e-07, 1.7435756e-08, -5.5237571e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-32.331, 1.42, 1.805),  # 1
        (500.007, 0.68, None),
        (-30.515, 1.1, 1.485),
        (20.313, 2.46, 1.55616),
        (-29.264, 1.15, None),  # 5
        (50.0, 3.07, 1.48749),
        (-9.23, 0.8, None),
        (0.0, d8, None),
        (-54.583, 1.8, 1.4902),
        (-67.319, 0.4, None),  # 10
        (-58.164, 1.85, 1.71564),
        (-34.898, 3.45, None),
        (-8.031, 1.1, 1.805),
        (-22.526, d14, None),  # 14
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
print(json.dumps(out))
