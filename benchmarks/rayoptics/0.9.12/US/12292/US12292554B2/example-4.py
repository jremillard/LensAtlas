"""Zoom lens, 18 elements, 7.898 to 244.437 mm, f/1.98 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.39  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d15, d24, d29
    1: (1e10, 0.687, 0.163, 73.029, 20.989, 2.764),
    2: (1e10, 20.991, 48.83, 4.059, 23.071, 0.682),
    3: (1631.839, 20.991, 48.83, 4.059, 9.045, 14.708),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    28: (0.0, -9.1122076e-06, 5.8779053e-08, -3.7405788e-08, -1.8318481e-10, -1.6194216e-11, -5.8791329e-12, -3.5918534e-13, -1.2336475e-14, -2.5020331e-16, 5.7927095e-17, -9.0842839e-18, 4.9574136e-20, -5.983432e-20, 4.4363718e-21, 2.8659492e-22, -5.7173664e-23, -8.7496819e-25),
    29: (0.0, 3.236003e-06, 3.6185421e-08, -3.116547e-08, -7.6495966e-10, 3.5025757e-11, -6.4441992e-12, -8.8750709e-14, -2.2572283e-14, -3.0144018e-16, 4.8517775e-18, 2.1557781e-18, 2.7053475e-19, -3.6361288e-20, -2.3676962e-21, -2.0388194e-22, 9.9654016e-24, -3.170932e-25),
}  # fmt: skip


def rows(d6, d8, d15, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (104.84418, 2.28, 1.99377),  # 1
        (70.15853, 1.0, None),
        (70.02345, 11.198, 1.43875),
        (1461.67725, 0.12, None),
        (92.39314, 5.148, 1.7956),  # 5
        (243.92932, d6, None),
        (52.63911, 5.711, 1.43307),
        (231.04931, d8, None),
        (106.15396, 1.028, 2.07433),
        (13.15798, 7.437, None),  # 10
        (-62.01983, 6.688, 2.02278),
        (-15.46075, 1.992, 1.90223),
        (45.88654, 0.353, None),
        (22.39312, 3.254, 1.44238),
        (171.42179, d15, None),  # 15
        (0.0, 3.253, None),
        (53.92293, 3.915, 1.85522),
        (-55.13137, 1.714, 1.79641),
        (47.21786, 1.732, None),
        (56.22673, 8.496, 1.50308),  # 20
        (-69.7623, 0.146, None),
        (59.3635, 4.176, 1.49708),
        (-42.74006, 1.002, 1.79844),
        (90.35618, d24, None),
        (83.97862, 9.242, 1.50308),  # 25
        (-23.44413, 0.95, 1.79844),
        (-99.37718, 0.242, None),
        (65.39779, 7.695, 1.58313),
        (-29.01762, d29, None),
        (-35.22578, 1.107, 1.79213),  # 30
        (29.54173, 7.913, 1.52413),
        (-23.43103, 2.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 8.376, None),  # 35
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
