"""Zoom lens, 16 elements, 22.5 to 215 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d32
    1: (0.899, 25.382, 3.86, 1.0, 30.638247),
    2: (22.153, 12.193, 1.1, 9.928, 51.975485),
    3: (47.451, 0.7, 1.066, 21.615, 51.675226),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 3.5804e-06, -2.6375e-08, 7.037e-10, -9.2104e-12, 6.6673e-14, -2.3702e-16, 3.2665e-19),
    25: (0.0, -3.1615e-05, -3.2752e-07, -1.0688e-08, -2.0845e-11, 1.6308e-12, 3.8056e-14, -6.2701e-16),
    26: (0.0, 7.1389e-05, 5.7136e-08, -1.1126e-08, 2.5719e-11, 2.3666e-12, 1.2981e-14, -4.3066e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (90.735, 0.95, 1.85026),  # 1
        (56.594, 7.14, 1.4931),
        (-400.314, 0.1, None),
        (49.902, 5.1, 1.4931),
        (201.322, d5, None),  # 5
        (80.816, 0.95, 1.8075),
        (16.132, 6.57, None),
        (-34.551, 0.95, 1.56873),
        (52.109, 0.1, None),
        (27.252, 3.83, 1.7985),  # 10
        (-53.451, 1.4, None),
        (-24.606, 0.95, 1.78831),
        (193.497, d13, None),
        (0.0, 0.1, None),
        (14.769, 5.77, 1.48749),  # 15
        (-37.788, 0.1, None),
        (18.837, 2.54, 1.48749),
        (13997.761, 1.44, None),
        (-21.158, 0.95, 1.80741),
        (46.332, d20, None),  # 20
        (34.358, 3.25, 1.51823),
        (-18.645, 0.1, None),
        (-26.459, 1.68, 1.80518),
        (-17.522, 0.1, None),
        (-24.716, 0.95, 1.7725),  # 25
        (31.031, 0.1, None),
        (15.216, 1.09, 1.5168),
        (16.756, d28, None),
        (22.882, 0.9, 1.85),
        (19.232, 0.5, None),  # 30
        (20.841, 2.8, 1.55232),
        (51.194, d32, None),  # 32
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
