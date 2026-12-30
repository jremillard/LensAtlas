"""Zoom lens, 16 elements, 35.8 to 101.999 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d23, d29, d33
    1: (0.8, 12.739, 20.496, 0.8, 53.253786),
    2: (9.659, 6.912, 10.541, 20.736, 53.252207),
    3: (16.997, 1.05, 0.85, 38.648, 53.249801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -6.1063e-07, -9.8958e-11, -4.0601e-11, 1.8101e-13),
    27: (0.0, 5.1348e-07, -1.2726e-09, 4.6168e-13, 2.2092e-15),
}  # fmt: skip


def rows(d6, d16, d23, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (407.4968, 1.7, 1.84666),  # 1
        (54.0904, 0.5737, None),
        (54.8839, 9.4, 1.7352),
        (-153.0809, 0.11, None),
        (37.2885, 5.6, 1.603),  # 5
        (95.9759, d6, None),
        (108.8229, 1.5, 1.735),
        (21.6404, 3.9844, None),
        (174.6614, 1.5, 1.735),
        (29.6712, 0.1019, None),  # 10
        (30.7657, 3.4, 1.84666),
        (79.6799, 2.8727, None),
        (-33.31, 1.5, 1.6779),
        (105.2171, 0.1, None),
        (57.834, 2.6, 1.84666),  # 15
        (326.6097, d16, None),
        (0.0, 1.0, None),
        (112.7208, 3.4, 1.7432),
        (-62.9846, 0.15, None),
        (54.2677, 3.6, 1.7432),  # 20
        (1278.5561, 3.0497, None),
        (-42.3324, 1.6, 1.834),
        (348.1419, d23, None),
        (119.3804, 3.4, 1.7432),
        (-208.1547, 0.3878, None),  # 25
        (-179.2366, 2.0, 1.84666),
        (107.8521, 0.8866, None),
        (407.6045, 5.3, 1.735),
        (-45.5738, d29, None),
        (100.3358, 6.3, 1.6583),  # 30
        (-60.2755, 1.4097, None),
        (-45.0761, 1.8, 1.80518),
        (-92.0081, d33, None),  # 33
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
