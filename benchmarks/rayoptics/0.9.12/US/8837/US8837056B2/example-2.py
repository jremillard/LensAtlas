"""Zoom lens, 14 elements, 1 to 3.94 mm, f/4.45 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d24
    1: (0.297, 0.248, 0.319, 0.066, 0.447483),
    2: (0.542, 0.112, 0.271, 0.114, 0.643366),
    3: (0.705, 0.028, 0.352, 0.034, 1.054173),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -2.29517, -196.039, 19716.8, -624609.0),
    20: (0.0, -3.96153, 0.0, 0.0, 0.0),
    21: (0.0, -8.42628, -149.727, 8982.28, -243759.0),
}  # fmt: skip


def rows(d5, d10, d16, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (1.467, 0.026, 1.8467),  # 1
        (0.979, 0.107, 1.497),
        (-2.367, 0.002, None),
        (1.089, 0.048, 1.4875),
        (2.365, d5, None),  # 5
        (-3.004, 0.021, 1.8042),
        (0.201, 0.056, 1.8467),
        (0.585, 0.041, None),
        (-0.388, 0.019, 1.8348),
        (-2.194, d10, None),  # 10
        (1.054, 0.054, 1.834),
        (-0.632, 0.007, None),
        (0.502, 0.066, 1.497),
        (-0.444, 0.012, 1.8467),
        (9.444, 0.016, None),  # 15
        (0.0, d16, None),
        (1.118, 0.052, 1.5168),
        (-0.378, 0.018, 1.9037),
        (-0.544, d19, None),
        (-4.322, 0.016, 1.5533),  # 20
        (0.268, 0.076, None),
        (0.428, 0.091, 1.6398),
        (-0.337, 0.016, 1.883),
        (9.205, d24, None),  # 24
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
