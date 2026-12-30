"""Wide projection zoom with an intermediate image, 7.25 to 7.78 mm, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1065.7157  # of the object

POSITIONS = {  # d30, d36, d38, d41, d45, d51, d53
    1: (80.0082, 2.0, 5.2896, 23.0156, 2.95, 15.32, 1.00778),
    2: (76.0752, 6.0639, 5.1586, 22.585, 2.8961, 15.8044, 1.01095),
    3: (71.4986, 10.7992, 5.0, 21.9978, 2.8254, 16.4624, 1.00847),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000121277, -5.82244e-07, -5.95006e-08, 1.77842e-09, -1.63746e-11, -5.8506e-14, 2.11902e-15, -1.08872e-17),
    2: (-0.811394, 0.000165003, -4.2044e-06, 3.97809e-09, 1.14779e-10, -1.71713e-12, 2.91519e-14, 6.24786e-16, -8.50847e-18),
    9: (0.0, 0.0, -1.1391e-05, 0.0, -2.46711e-08, 0.0, -1.20244e-11, 0.0, -1.6714e-12),
    10: (0.0, 0.0, 5.61069e-06, 0.0, 9.40124e-09, 0.0, 3.22652e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d38, d41, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (470.3789, 10.0, 1.5094),  # 1
        (46.4008, 22.2428, None),
        (62.8624, 3.5, 1.8042),
        (35.0485, 8.234, None),
        (54.2515, 2.5, 1.8042),  # 5
        (26.468, 20.4579, None),
        (-58.2382, 9.5953, 1.8042),
        (-54.9743, 13.4888, None),
        (-21.8338, 8.921, 1.51633),
        (-19.1631, 0.2, None),  # 10
        (-170.5259, 8.8252, 1.497),
        (-25.3435, 0.2, None),
        (-27.5273, 2.5, 1.86966),
        (547.773, 0.6624, None),
        (-2910.6433, 12.0197, 1.497),  # 15
        (-34.9479, 0.2, None),
        (569.0577, 13.0012, 1.497),
        (-54.0335, 52.4339, None),
        (113.0889, 14.0, 1.92286),
        (-255.9116, 0.2, None),  # 20
        (35.5102, 11.5302, 1.92286),
        (48.8921, 8.5723, None),
        (149.6327, 3.1154, 1.8042),
        (39.727, 18.6868, None),
        (-81.9807, 4.4145, 1.738),  # 25
        (-58.0841, 0.4788, None),
        (-54.4103, 4.0, 1.755),
        (102.1464, 28.8744, None),
        (-123.1125, 8.1439, 1.86966),
        (-51.514, d30, None),  # 30
        (459.4443, 6.6046, 1.59282),
        (-51.6086, 0.2, None),
        (-52.2572, 1.5, 1.5927),
        (-166.7741, 0.2, None),
        (131.9952, 4.0493, 1.497),  # 35
        (-805.2913, d36, None),
        (35.8877, 5.9533, 1.5927),
        (87.8037, d38, None),
        (0.0, 2.9165, None),
        (64.62, 1.5, 1.5168),  # 40
        (25.2736, d41, None),
        (-37.7546, 1.5, 1.738),
        (79.1616, 0.4535, None),
        (91.4485, 7.7644, 1.437),
        (-42.4167, d45, None),  # 45
        (70.6794, 9.5527, 1.497),
        (-80.5033, 8.0236, None),
        (57.6449, 2.5, 1.673),
        (38.8987, 1.1057, None),
        (42.0314, 14.8153, 1.437),  # 50
        (-78.9386, d51, None),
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
