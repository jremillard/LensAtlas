"""Wide projection zoom with an intermediate image, 7.23 to 7.75 mm, example 6. RayOptics 0.9.12.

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
    1: (65.746, 2.2088, 12.5772, 15.32, 1.01594),
    2: (63.0911, 4.8638, 12.4452, 15.4518, 1.02379),
    3: (60.0737, 7.8811, 12.2397, 15.6573, 1.02437),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -1.74067e-05, -8.55706e-07, 2.47548e-08, -5.7112e-11, -2.95249e-12, 6.30469e-15, 4.04186e-16, -2.73602e-18),
    2: (-1.29979, 3.56842e-06, -2.46793e-06, 9.34818e-09, 2.89223e-10, -1.38298e-13, -1.85781e-14, -2.48923e-16, 2.68573e-18),
    9: (0.0, 0.0, 2.51303e-05, 0.0, 1.94136e-07, 0.0, -4.58227e-10, 0.0, 4.69317e-13),
    10: (0.0, 0.0, 2.81131e-05, 0.0, 1.45179e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (99.6658, 10.0, 1.5094),  # 1
        (31.1543, 21.1621, None),
        (57.062, 3.5, 1.8042),
        (36.9308, 7.7338, None),
        (50.812, 2.5, 1.7433),  # 5
        (27.515, 15.3174, None),
        (-205.4193, 28.1595, 1.5927),
        (-642.5947, 6.0697, None),
        (-16.1123, 3.6734, 1.58699),
        (-18.2777, 0.2, None),  # 10
        (-302.6575, 10.8666, 1.497),
        (-20.2953, 0.2, None),
        (-27.2444, 2.5, 1.86966),
        (-3012.8583, 0.4837, None),
        (-539.6206, 11.679, 1.497),  # 15
        (-33.6402, 0.2, None),
        (-180.3627, 7.1779, 1.48749),
        (-62.8668, 0.2, None),
        (456.3457, 10.0, 1.497),
        (-87.384, 69.0323, None),  # 20
        (143.6254, 12.9749, 1.92286),
        (-438.5871, 0.2, None),
        (44.6277, 13.5855, 1.92286),
        (62.7701, 25.9668, None),
        (1119.0976, 3.0, 1.7725),  # 25
        (38.0447, 11.5999, None),
        (-248.6677, 2.5, 1.6968),
        (143.5243, 19.8939, None),
        (-149.6672, 6.4417, 1.86966),
        (-56.092, d30, None),  # 30
        (-663.2297, 4.7521, 1.6968),
        (-52.4221, 0.2, None),
        (-54.076, 1.5, 1.738),
        (-100.662, 0.2, None),
        (120.8386, 3.5494, 1.59282),  # 35
        (-594.1675, d36, None),
        (27.6906, 8.1956, 1.5927),
        (-222.2525, 0.2, None),
        (0.0, 0.593, None),
        (-283.0008, 2.0, 1.673),  # 40
        (23.8762, 10.7491, None),
        (-32.1221, 2.0, 1.673),
        (62.9448, 0.6016, None),
        (83.7399, 6.3394, 1.437),
        (-34.3225, d45, None),  # 45
        (80.5354, 9.6127, 1.497),
        (-63.5879, 1.5703, None),
        (44.3219, 2.5, 1.62299),
        (36.5097, 7.8869, None),
        (46.155, 12.1299, 1.437),  # 50
        (-138.8357, d51, None),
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
