"""Wide projection zoom with an intermediate image, 7.28 to 7.80 mm, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1065.7157  # of the object

POSITIONS = {  # d30, d32, d34, d36, d45, d47, d49, d53
    1: (79.7849, 2.3452, 3.0465, 2.0, 3.157, 4.5101, 4.0, 1.00289),
    2: (76.8891, 2.1673, 2.6569, 5.4633, 3.0692, 4.5175, 4.0804, 1.01065),
    3: (73.7081, 2.0, 2.0, 9.4686, 2.9663, 4.5349, 4.1658, 1.01871),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000117463, -2.31628e-07, -6.59395e-08, 1.8131e-09, -1.60936e-11, -6.10381e-14, 2.0944e-15, -1.06332e-17),
    2: (-0.825922, 0.000159536, -4.03112e-06, 5.08423e-09, 1.00553e-10, -1.90015e-12, 2.915e-14, 6.51056e-16, -8.49456e-18),
    9: (0.0, 0.0, -2.18898e-05, 0.0, -7.41292e-08, 0.0, 4.43382e-11, 0.0, -2.46623e-12),
    10: (0.0, 0.0, 3.98821e-06, 0.0, 2.26149e-09, 0.0, 2.47661e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d32, d34, d36, d45, d47, d49, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (689.851, 10.0, 1.5094),  # 1
        (47.677, 21.8635, None),
        (64.317, 3.5, 1.8042),
        (34.7559, 8.1304, None),
        (53.6494, 2.5, 1.8042),  # 5
        (26.3114, 22.1342, None),
        (-51.6589, 9.5607, 1.8042),
        (-49.6418, 12.9851, None),
        (-26.2518, 9.3355, 1.51633),
        (-18.8671, 0.2, None),  # 10
        (-72.1434, 8.8274, 1.497),
        (-23.2754, 0.2, None),
        (-26.117, 2.5, 1.86966),
        (778.4939, 0.6123, None),
        (-1722.013, 11.4452, 1.497),  # 15
        (-37.9471, 0.2, None),
        (3317.5604, 14.4862, 1.497),
        (-48.0636, 50.743, None),
        (120.7518, 14.0, 1.92286),
        (-239.7777, 3.1313, None),  # 20
        (35.0939, 11.023, 1.92286),
        (47.2684, 8.3723, None),
        (157.562, 3.1473, 1.8042),
        (39.8252, 16.9774, None),
        (-103.584, 4.8236, 1.738),  # 25
        (-63.2783, 0.7049, None),
        (-56.5321, 4.0, 1.755),
        (89.0688, 27.2676, None),
        (-117.8084, 9.176, 1.86966),
        (-49.0939, d30, None),  # 30
        (450.0209, 7.9205, 1.59282),
        (-55.868, d32, None),
        (-54.842, 1.5, 1.5927),
        (-154.2202, d34, None),
        (154.8385, 4.1947, 1.497),  # 35
        (-218.5691, d36, None),
        (34.89, 5.4297, 1.5927),
        (91.0623, 2.308, None),
        (0.0, 5.544, None),
        (93.1356, 1.5, 1.5168),  # 40
        (23.6725, 16.445, None),
        (-35.5157, 1.5, 1.738),
        (120.0935, 0.2244, None),
        (122.7713, 7.3471, 1.437),
        (-37.7251, d45, None),  # 45
        (65.4764, 11.0445, 1.497),
        (-86.7431, d47, None),
        (53.4418, 2.5, 1.673),
        (37.63, d49, None),
        (46.317, 14.7521, 1.437),  # 50
        (-67.9783, 15.32, None),
        (0.0, 41.779, 1.5168),
        (0.0, d53, None),  # 53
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
