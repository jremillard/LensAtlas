"""Wide projection zoom with an intermediate image, 7.23 to 7.74 mm, example 7. RayOptics 0.9.12.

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
    1: (60.965, 2.197, 12.6019, 15.3292, 1.01775),
    2: (58.3362, 4.8259, 12.462, 15.469, 1.02488),
    3: (55.3677, 7.7943, 12.2498, 15.6813, 1.02469),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -1.52651e-05, -9.94232e-07, 2.44429e-08, -1.9573e-11, -3.08842e-12, 2.25161e-15, 4.13973e-16, -2.55437e-18),
    2: (-1.34729, 9.87687e-06, -2.47222e-06, 9.33782e-09, 2.90162e-10, -1.04007e-13, -1.8201e-14, -2.48249e-16, 2.59959e-18),
    9: (0.0, 0.0, 2.53409e-05, 0.0, 2.16366e-07, 0.0, -3.24181e-10, 0.0, 1.24182e-13),
    10: (0.0, 0.0, 2.70872e-05, 0.0, 1.50922e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (94.8365, 8.0, 1.5094),  # 1
        (32.6577, 9.8929, None),
        (61.2628, 4.0, 1.8042),
        (45.7793, 20.0813, None),
        (79.1932, 2.6604, 1.7433),  # 5
        (29.2381, 22.003, None),
        (-115.0677, 14.2944, 1.5927),
        (-125.9307, 14.2519, None),
        (-15.4113, 3.4845, 1.58699),
        (-17.5197, 0.2, None),  # 10
        (-154.2176, 9.4206, 1.497),
        (-20.4812, 0.2, None),
        (-27.5508, 2.5, 1.86966),
        (2376.065, 0.6258, None),
        (-1176.1618, 11.7211, 1.497),  # 15
        (-37.1145, 0.5006, None),
        (-155.7423, 7.8625, 1.48749),
        (-54.4748, 0.2, None),
        (869.1673, 10.0, 1.497),
        (-77.3974, 80.2441, None),  # 20
        (136.3556, 13.1277, 1.92286),
        (-534.3728, 0.2, None),
        (45.7079, 14.0, 1.92286),
        (65.1852, 23.7366, None),
        (383.5382, 3.5, 1.7725),  # 25
        (38.1962, 11.9852, None),
        (-272.9371, 2.5, 1.6968),
        (103.7903, 19.8124, None),
        (-215.4558, 6.4675, 1.86966),
        (-61.7041, d30, None),  # 30
        (-564.6674, 4.8181, 1.6968),
        (-56.3091, 0.2, None),
        (-58.4611, 1.5704, 1.738),
        (-97.5124, 3.9642, None),
        (123.371, 3.4677, 1.59282),  # 35
        (-494.1744, d36, None),
        (27.477, 8.0791, 1.5927),
        (-193.8575, 0.2, None),
        (0.0, 0.6389, None),
        (-234.4536, 2.0, 1.673),  # 40
        (23.5164, 8.7182, None),
        (-32.1253, 2.0, 1.673),
        (65.0356, 0.673, None),
        (94.7602, 6.3986, 1.437),
        (-33.4925, d45, None),  # 45
        (81.6717, 14.2401, 1.497),
        (-62.1881, 0.2772, None),
        (44.3388, 2.5, 1.62299),
        (36.7728, 6.8173, None),
        (45.417, 12.1212, 1.437),  # 50
        (-147.5021, d51, None),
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
