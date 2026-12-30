"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (6.125, 23.057, 9.353593),
    2: (6.65, 18.139, 25.046652),
    3: (7.625, 14.5, 49.796941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -8.858e-05, -2.1947e-07, -2.1425e-08, 8.104e-10, -1.1824e-11),
    4: (0.0, 1.2252e-05, 7.219e-09, -2.1386e-09, -2.8989e-12, -2.6437e-14),
    6: (-0.31919, 3.3088e-05, 1.6942e-07, -1.785e-10, 2.2719e-13, 3.5169e-14),
    8: (0.0019, 2.9143e-05, -7.079e-08, -3.3869e-10, -2.1763e-12, -7.7879e-14),
    9: (-0.06922, 4.0781e-06, 3.2352e-08, -8.7018e-10, 1.7369e-12, 1.848e-15),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-38.976, 1.8, 1.5168),  # 1
        (-14.992, 1.0, None),
        (-16.054, 1.0, 1.77551),
        (290.287, d4, None),
        (26.802, 4.5, 1.5168),  # 5
        (-14.117, 2.0, None),
        (0.0, d7, None),
        (-13.611, 1.044, 1.7495),
        (-138.027, d9, None),  # 9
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
