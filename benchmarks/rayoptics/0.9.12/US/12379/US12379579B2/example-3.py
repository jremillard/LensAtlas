"""Wide projection zoom with an intermediate image, 7.25 to 7.76 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1066.0  # of the object

POSITIONS = {  # d32, d38, d47, d53, d55
    1: (34.3954, 2.0, 11.6892, 15.32, 1.01858),
    2: (31.8072, 4.5882, 11.6283, 15.3808, 1.03157),
    3: (28.8643, 7.5311, 11.4986, 15.5105, 1.03656),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, -4.98082e-05, 1.02415e-06, -2.94689e-08, 7.04235e-10, -6.53517e-12, -1.32511e-14, 4.97035e-16, -1.16266e-18, 1.10076e-22, -1.04222e-23, -7.34121e-26, -1.19521e-26, 5.84967e-29, -1.36553e-32, -1.81844e-33, -1.06538e-35, -2.1362e-37, -9.95976e-39),
    2: (-0.95417, -1.48327e-05, -2.41212e-06, -5.68248e-10, 1.08199e-10, -3.03274e-13, 3.4563e-15, 9.09825e-17, 4.23242e-18, -4.7606e-21, -5.81989e-22, -8.46992e-24, 8.97671e-26, -4.55046e-28, -3.818e-30, 1.48597e-32, 1.41251e-33, 3.8098e-35, -4.85676e-37),
}  # fmt: skip


def rows(d32, d38, d47, d53, d55):
    """Surfaces 1 to 55: radius (0 is flat), thickness, index."""
    return [
        (89.9963, 8.5939, 1.5094),  # 1
        (29.8329, 25.7399, None),
        (73.6809, 4.0, 1.72916),
        (37.6212, 11.0747, None),
        (68.6776, 2.5, 1.72916),  # 5
        (26.4667, 24.87, None),
        (-82.7295, 3.0, 1.48749),
        (193.2758, 0.2, None),
        (55.4014, 13.8672, 1.497),
        (-38.6126, 0.9007, None),  # 10
        (-23.1081, 2.9937, 1.738),
        (338.0941, 0.2, None),
        (243.7939, 5.9823, 1.497),
        (-22.3813, 0.2, None),
        (-33.8189, 2.5, 1.86966),  # 15
        (-3046.3055, 1.0082, None),
        (-129.3606, 6.9058, 1.497),
        (-29.325, 0.2, None),
        (-157.8022, 5.5754, 1.72916),
        (-52.9266, 0.2, None),  # 20
        (137.6825, 9.0867, 1.497),
        (-82.2718, 70.0382, None),
        (144.333, 9.4541, 1.92286),
        (-743.8335, 0.2, None),
        (46.398, 10.8283, 1.92286),  # 25
        (67.8526, 31.3693, None),
        (-134.1781, 3.4951, 1.59349),
        (58.0247, 26.8461, None),
        (-174.5303, 4.0, 1.48749),
        (113.9923, 4.7596, None),  # 30
        (-224.815, 8.2467, 1.86966),
        (-58.1514, d32, None),
        (146.5238, 3.0, 1.738),
        (74.4294, 1.691, None),
        (142.7374, 4.6551, 1.72916),  # 35
        (-204.2058, 36.1208, None),
        (255.7013, 4.7747, 1.59282),
        (-76.1399, d38, None),
        (0.0, 0.0, None),
        (27.7088, 8.3883, 1.5927),  # 40
        (-171.9843, 0.2053, None),
        (-246.1182, 2.0, 1.65844),
        (23.6571, 12.4724, None),
        (-30.4104, 2.0, 1.738),
        (64.9471, 0.441, None),  # 45
        (76.9583, 6.7923, 1.437),
        (-31.5345, d47, None),
        (78.7441, 11.6374, 1.497),
        (-64.615, 0.2, None),
        (48.3394, 2.5, 1.673),  # 50
        (36.0577, 3.2536, None),
        (40.8585, 14.8776, 1.437),
        (-117.532, d53, None),
        (0.0, 41.75, 1.5168),
        (0.0, d55, None),  # 55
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
