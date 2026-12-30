"""Wide projection zoom with an intermediate image, 7.22 to 7.73 mm, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 43
EPD = 0.36  # no value depends on it
DISTANCE = 1100.0  # of the object

POSITIONS = {  # d30, d32, d34, d40, d45, d61
    1: (5.136, 11.8825, 77.2499, 2.336, 16.8986, 0.01217),
    2: (4.4478, 12.164, 74.6008, 6.5824, 15.7081, 0.01841),
    3: (3.5907, 12.5093, 71.6985, 11.1561, 14.5486, 0.02622),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 3.51052e-05, -6.50035e-07, -3.56593e-08, 1.52395e-09, -1.70058e-11, -4.88886e-14, 2.31822e-15, -1.29625e-17),
    2: (-0.81307, 7.28199e-05, -4.67421e-06, 9.0525e-09, 1.40447e-10, 6.64689e-13, 4.39462e-15, 3.0747e-16, -7.80113e-18),
    11: (0.0, 0.0, -1.78833e-05, 0.0, -3.25591e-08, 0.0, -1.60452e-10, 0.0, -1.00596e-12),
    12: (0.0, 0.0, 3.42081e-06, 0.0, 4.301e-09, 0.0, 5.56065e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d32, d34, d40, d45, d61):
    """Surfaces 1 to 61: radius (0 is flat), thickness, index."""
    return [
        (107.6869, 9.7284, 1.5094),  # 1
        (34.6322, 22.563, None),
        (70.8753, 3.5, 1.72916),
        (35.9085, 9.4243, None),
        (61.5143, 2.55, 1.8348),  # 5
        (25.6119, 19.0547, None),
        (-100.0163, 15.0, 1.8042),
        (596.7687, 1.7585, None),
        (183.2558, 8.8066, 1.8042),
        (-87.6124, 9.1733, None),  # 10
        (-26.0098, 9.4352, 1.51623),
        (-19.9564, 0.5, None),
        (-313.2235, 8.27, 1.497),
        (-26.1154, 1.5452, None),
        (-30.5061, 2.5, 1.86966),  # 15
        (147.3687, 0.6056, None),
        (158.0122, 12.5, 1.497),
        (-38.4284, 1.455, None),
        (-239.3985, 5.3035, 1.497),
        (-71.6779, 50.7971, None),  # 20
        (179.8636, 11.9043, 1.92286),
        (-171.0668, 0.2, None),
        (46.1984, 6.7348, 1.92286),
        (54.5128, 0.2, None),
        (39.4281, 8.231, 1.92286),  # 25
        (49.0888, 9.0508, None),
        (202.3116, 2.65, 1.8042),
        (50.1373, 29.9055, None),
        (-41.1822, 11.0, 1.92286),
        (-43.9998, d30, None),  # 30
        (-70.5981, 11.0, 1.738),
        (102.8064, d32, None),
        (-166.3063, 9.685, 1.86966),
        (-51.3389, d34, None),
        (536.3066, 15.0, 1.59282),  # 35
        (-65.3696, 5.9898, None),
        (-65.394, 2.0, 1.5927),
        (-258.0555, 0.2, None),
        (162.6669, 4.9555, 1.497),
        (-162.6669, d40, None),  # 40
        (42.9238, 5.1384, 1.5927),
        (99.3402, 4.2894, None),
        (0.0, 7.9624, None),
        (76.7406, 1.5, 1.51633),
        (30.9079, d45, None),  # 45
        (-51.9945, 1.5622, 1.738),
        (64.1571, 3.0163, None),
        (184.9223, 5.7707, 1.437),
        (-53.2955, 1.0, None),
        (59.8376, 9.0233, 1.497),  # 50
        (-110.8717, 7.3466, None),
        (52.9755, 2.5, 1.673),
        (37.4727, 3.4183, None),
        (44.4411, 18.6928, 1.437),
        (-63.5826, 7.7248, None),  # 55
        (0.0, 39.329, 1.5168),
        (0.0, 4.5952, None),
        (0.0, 0.55, 1.5168),
        (0.0, 4.0, None),
        (0.0, 1.9, 1.5168),  # 60
        (0.0, d61, None),  # 61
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
