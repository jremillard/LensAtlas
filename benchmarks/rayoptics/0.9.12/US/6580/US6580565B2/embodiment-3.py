"""Zoom lens, 10 elements, 8.1 to 28.75 mm, f/2.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d17, d21
    1: (2.0, 19.64, 2.83, 1.987986),
    2: (8.49, 6.47, 10.23, 1.976468),
    3: (9.92, 1.55, 18.02, 1.951627),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00052491, -8.7439e-06, -4.0277e-08),
    18: (0.0, 5.9492e-05, -2.9752e-07, 7.1328e-09),
}  # fmt: skip


def rows(d2, d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.606, 3.49, 1.48749),  # 1
        (-60.411, d2, None),
        (-52.275, 1.0, 1.83481),
        (11.056, 2.23, None),
        (-25.361, 1.0, 1.83481),  # 5
        (72.689, 2.78, None),
        (34.413, 2.04, 1.80518),
        (-44.443, d8, None),
        (0.0, 0.93, None),
        (14.353, 2.05, 1.6968),  # 10
        (-122.498, 0.1, None),
        (10.626, 2.7, 1.60311),
        (-43.93, 3.55, 1.80518),
        (11.568, 2.97, None),
        (13.464, 2.05, 1.58913),  # 15
        (-414.0, 1.0, 1.61772),
        (8.834, d17, None),
        (20.393, 2.4, 1.58913),
        (-36.803, 1.81, None),
        (0.0, 2.0, 1.51633),  # 20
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
