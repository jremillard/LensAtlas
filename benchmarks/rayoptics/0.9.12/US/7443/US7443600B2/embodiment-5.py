"""Zoom lens, 8 elements, 5.08 to 10.73 mm, f/2.4 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d6, d7, d12, d17
    1: (4.65, 14.08, 0.75, 2.4, 3.729909),
    2: (9.09, 5.68, 1.02, 6.09, 3.730441),
    3: (9.02, 2.51, 1.25, 9.1, 3.73443),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.04314704, -0.000154363, -2.95368e-07, -6.05464e-07),
    8: (0.815864, -0.00104246, -3.91678e-06, -4.8294e-06),
}  # fmt: skip


def rows(d2, d6, d7, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.0, 1.2, 1.48749),  # 1
        (12.02, d2, None),
        (24.047, 1.0, 1.6935),
        (5.215, 2.37, None),
        (6.834, 1.6, 1.84666),  # 5
        (8.551, d6, None),
        (0.0, d7, None),
        (5.473, 2.5, 1.6935),
        (162.507, 0.8, 1.69895),
        (4.632, 0.53, None),  # 10
        (8.174, 2.4, 1.6968),
        (-23.431, d12, None),
        (23.684, 2.0, 1.48749),
        (-21.027, 0.8, 1.80518),
        (-55.615, 1.4, None),  # 15
        (0.0, 2.0, 1.51633),
        (0.0, d17, None),  # 17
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
