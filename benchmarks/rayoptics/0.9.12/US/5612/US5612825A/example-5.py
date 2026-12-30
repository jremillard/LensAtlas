"""Zoom lens, 10 elements, 1 to 7.65 mm, f/1.47 to 2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.18, 2.29, 1.06, 0.9322717),
    2: (1.46, 1.0, 0.52, 1.486017),
    3: (2.22, 0.25, 1.15, 0.8476463),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.312812, -0.0157777, 0.00730546, -0.292454),
    12: (-0.0566843, -0.0287006, 0.00528101, -0.00168777),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6.679, 0.156, 1.80518),  # 1
        (2.978, 0.782, 1.60311),
        (-23.827, 0.023, None),
        (2.513, 0.469, 1.6485),
        (7.028, d5, None),  # 5
        (3.338, 0.078, 1.883),
        (0.867, 0.504, None),
        (-1.068, 0.078, 1.65844),
        (1.438, 0.297, 1.84666),
        (-6.072, d10, None),  # 10
        (0.0, 0.2191, None),
        (2.765, 0.579, 1.58913),
        (-4.644, d13, None),
        (7.115, 0.093, 1.84666),
        (1.908, 0.657, 1.48749),  # 15
        (-3.431, 0.023, None),
        (3.301, 0.359, 1.48749),
        (-6.719, 0.782, None),
        (0.0, 0.79, 1.51633),
        (0.0, d20, None),  # 20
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
