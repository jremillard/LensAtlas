"""Wide projection zoom with an intermediate image, 7.22 to 7.73 mm, example 5. RayOptics 0.9.12.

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
    1: (5.1454, 11.9931, 79.0173, 2.5217, 16.6952, 0.01384),
    2: (4.4626, 12.223, 76.4053, 6.643, 15.6388, 0.01943),
    3: (3.6196, 12.5159, 73.535, 11.0569, 14.6452, 0.02646),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 3.5056e-05, -6.26647e-07, -3.64379e-08, 1.53157e-09, -1.70058e-11, -4.88886e-14, 2.31486e-15, -1.29625e-17),
    2: (-0.81322, 7.38627e-05, -4.69123e-06, 8.97173e-09, 1.4098e-10, 6.82314e-13, 4.57316e-15, 3.06921e-16, -7.86124e-18),
    11: (0.0, 0.0, -1.86266e-05, 0.0, -3.61032e-08, 0.0, -1.69497e-10, 0.0, -1.12305e-12),
    12: (0.0, 0.0, 3.39082e-06, 0.0, 4.78562e-09, 0.0, 2.25262e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d32, d34, d40, d45, d61):
    """Surfaces 1 to 61: radius (0 is flat), thickness, index."""
    return [
        (107.3264, 9.7533, 1.5094),  # 1
        (34.5855, 23.0669, None),
        (69.9742, 3.5, 1.72916),
        (35.3921, 8.8377, None),
        (57.6526, 2.55, 1.8348),  # 5
        (24.7467, 19.9229, None),
        (-95.314, 15.0, 1.8042),
        (600.0366, 1.7688, None),
        (167.2017, 8.8091, 1.8042),
        (-79.6225, 7.7061, None),  # 10
        (-25.2771, 8.8604, 1.51623),
        (-19.4437, 0.5, None),
        (-277.4407, 8.246, 1.497),
        (-25.7398, 1.5933, None),
        (-29.6917, 2.5, 1.86966),  # 15
        (140.5219, 0.6276, None),
        (153.6347, 12.5, 1.497),
        (-38.5663, 3.1694, None),
        (-224.3025, 5.5929, 1.497),
        (-69.3234, 48.0718, None),  # 20
        (179.1434, 12.2513, 1.92286),
        (-166.7204, 0.2, None),
        (45.7782, 6.5402, 1.92286),
        (52.9825, 0.2, None),
        (39.2916, 8.37, 1.92286),  # 25
        (48.9751, 9.2785, None),
        (216.193, 2.65, 1.8042),
        (49.9707, 29.6932, None),
        (-41.2194, 11.0, 1.92286),
        (-44.0, d30, None),  # 30
        (-71.2672, 11.0, 1.738),
        (105.8787, d32, None),
        (-167.8161, 9.7728, 1.86966),
        (-51.5579, d34, None),
        (836.0043, 15.0, 1.59282),  # 35
        (-63.1468, 5.3356, None),
        (-62.5692, 2.0, 1.5927),
        (-211.8141, 0.2, None),
        (162.8564, 4.9576, 1.497),
        (-162.8564, d40, None),  # 40
        (43.5119, 5.1497, 1.5927),
        (104.6245, 4.2308, None),
        (0.0, 7.9387, None),
        (84.9651, 1.5, 1.51633),
        (31.6487, d45, None),  # 45
        (-54.3657, 1.5, 1.738),
        (61.4402, 3.0192, None),
        (168.7606, 5.7441, 1.437),
        (-54.7735, 1.0, None),
        (57.7982, 10.3725, 1.497),  # 50
        (-117.0169, 6.218, None),
        (53.0939, 2.5, 1.673),
        (37.1336, 3.5333, None),
        (44.556, 18.7963, 1.437),
        (-62.1205, 7.7248, None),  # 55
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
