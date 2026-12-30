"""Zoom lens, 11 elements, 9.22 to 53.49 mm, f/1.43 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d21
    1: (1.495, 14.509, 9.92, 7.081959),
    2: (13.133, 11.179, 1.612, 7.046286),
    3: (18.214, 2.495, 5.215, 7.035051),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-5.84099, 0.0, 0.0, 0.0, 0.0),
    16: (-0.757062, -5.318318e-05, 7.207075e-07, -2.140706e-09, 3.281086e-11),
}  # fmt: skip


def rows(d5, d10, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (83.1671, 0.9, 1.805),  # 1
        (29.1023, 8.043, 1.516),
        (-69.6248, 0.1, None),
        (23.3625, 4.693, 1.691),
        (81.4355, d5, None),  # 5
        (377.836, 0.9, 1.72),
        (9.60466, 3.011, None),
        (-12.8277, 0.9, 1.691),
        (11.0925, 2.411, 1.847),
        (68.6848, d10, None),  # 10
        (30.8609, 3.0, 1.516),
        (-33.9288, d12, None),
        (0.0, 9.517, None),
        (19.3913, 9.558, 1.806),
        (-21.816, 0.635, None),  # 15
        (-15.009, 0.9, 1.847),
        (13.7192, 1.227, None),
        (20.2903, 5.548, 1.806),
        (-17.6929, 5.0, None),
        (0.0, 7.5, 1.516),  # 20
        (0.0, d21, None),  # 21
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
