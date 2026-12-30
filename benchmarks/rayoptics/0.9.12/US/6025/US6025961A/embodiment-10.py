"""Zoom lens, 7 elements, 7.2 to 20.8 mm, f/3.56 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (17.273, 2.857, 6.117802),
    2: (7.558, 7.478, 6.123151),
    3: (1.835, 15.321, 6.126112),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00020241, -6.1087e-06, 2.6104e-07, -7.5184e-09, -4.5052e-11),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (12.731, 0.952, 1.781),  # 1
        (6.618, 2.476, None),
        (26.535, 0.952, 1.805),
        (7.583, 1.127, None),
        (11.223, 2.571, 1.84506),  # 5
        (35.591, d6, None),
        (0.0, 1.5, None),
        (11.221, 2.226, 1.6228),
        (-36.249, 0.109, None),
        (6.585, 1.683, 1.6228),  # 10
        (18.995, 0.355, None),
        (-227.814, 2.361, 1.80518),
        (5.124, 1.398, None),
        (13.398, 1.92, 1.65446),
        (-25.464, d15, None),  # 15
        (0.0, 3.81, 1.5168),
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
