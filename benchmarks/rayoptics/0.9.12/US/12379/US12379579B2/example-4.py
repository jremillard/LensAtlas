"""Wide projection zoom with an intermediate image, 7.25 to 7.76 mm, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1066.0  # of the object

POSITIONS = {  # d30, d36, d45, d51, d53
    1: (70.7792, 2.0407, 12.4233, 15.32, 1.01429),
    2: (68.0418, 4.7781, 12.3107, 15.4325, 1.02263),
    3: (64.9273, 7.8926, 12.1307, 15.6125, 1.02545),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -5.32341e-06, -1.08236e-06, 2.61031e-08, -4.27853e-11, -3.00834e-12, 5.23078e-15, 4.08999e-16, -2.64786e-18),
    2: (-1.22711, 1.51511e-05, -2.64143e-06, 7.26941e-09, 2.79585e-10, 3.1597e-14, -1.39833e-14, -1.99424e-16, 1.77284e-18),
    9: (0.0, 0.0, 1.92717e-05, 0.0, 1.99778e-07, 0.0, -7.68502e-10, 0.0, -1.41298e-13),
    10: (0.0, 0.0, 2.60433e-05, 0.0, 1.52935e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (102.8967, 10.0, 1.5094),  # 1
        (31.5835, 20.9023, None),
        (52.4939, 3.5, 1.8042),
        (38.0681, 11.1123, None),
        (66.6275, 2.5, 1.7433),  # 5
        (25.9155, 14.6151, None),
        (-476.1542, 29.7376, 1.5927),
        (1818.5244, 2.8747, None),
        (-17.7905, 3.5146, 1.58699),
        (-18.7951, 0.2, None),  # 10
        (-596.5658, 10.0348, 1.497),
        (-18.3516, 0.2, None),
        (-21.7404, 2.5, 1.86966),
        (-618.6142, 0.4379, None),
        (-312.6937, 10.5552, 1.497),  # 15
        (-31.4952, 0.2, None),
        (-196.1659, 7.1764, 1.48749),
        (-60.1867, 1.9544, None),
        (-346.5829, 10.0, 1.497),
        (-59.5581, 54.3482, None),  # 20
        (167.4804, 12.8262, 1.92286),
        (-331.2128, 8.1768, None),
        (45.6593, 12.999, 1.92286),
        (66.2606, 29.7629, None),
        (-248.9503, 3.0, 1.7725),  # 25
        (54.4369, 7.7842, None),
        (-159.5461, 2.5, 1.6968),
        (100.513, 17.5857, None),
        (-240.9402, 8.6186, 1.86966),
        (-53.2805, d30, None),  # 30
        (-5306.7062, 4.9138, 1.6968),
        (-53.1068, 0.2, None),
        (-53.9928, 1.5, 1.738),
        (-111.8348, 2.739, None),
        (150.5459, 3.5047, 1.59282),  # 35
        (-331.21, d36, None),
        (27.9749, 8.3258, 1.5927),
        (-188.8219, 0.2, None),
        (0.0, 0.7302, None),
        (-210.5599, 2.0, 1.673),  # 40
        (24.3165, 11.5417, None),
        (-31.4763, 2.0, 1.673),
        (63.6716, 0.5201, None),
        (79.8201, 6.4146, 1.437),
        (-33.7487, d45, None),  # 45
        (81.765, 9.7873, 1.497),
        (-63.075, 1.7108, None),
        (46.0282, 2.5, 1.62299),
        (36.595, 5.9839, None),
        (43.9959, 12.498, 1.437),  # 50
        (-142.7142, d51, None),
        (0.0, 41.75, 1.5168),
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
