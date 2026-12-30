"""Zoom lens, 19 elements, 28.8615 to 72.7476 mm, f/2.9003 to 2.912. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (3.4266, 12.9613, 8.3455, 35.3233),
    2: (13.8084, 5.7232, 3.4872, 46.5242),
    3: (34.878, 0.5004, 1.1191, 57.5264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 9.2161e-06, -1.61619e-10, 2.55874e-11, -9.47994e-14, 3.34149e-16),
    14: (0.0, -3.6515e-06, -1.82836e-08, 7.95403e-11, -3.10116e-13, 0.0),
    28: (0.0, -1.91716e-05, -3.37346e-08, 9.83411e-11, -6.77413e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (273.7418, 0.8, 1.92286),  # 1
        (127.6778, 4.3414, 1.618),
        (1159.8271, 0.2, None),
        (54.6742, 5.354, 1.6968),
        (120.5502, d5, None),  # 5
        (92.7077, 0.3, 1.5146),
        (68.4825, 1.0, 1.72916),
        (17.2217, 6.5362, None),
        (-52.368, 0.8, 1.60562),
        (20.8717, 5.5815, 1.76182),  # 10
        (-123.0575, 6.4748, None),
        (-18.2473, 0.8, 1.6968),
        (-29.4806, 0.2, 1.5146),
        (-29.4806, d14, None),
        (0.0, 1.0, None),  # 15
        (58.9832, 1.0, 1.92286),
        (36.2082, 10.3244, 1.497),
        (-20.6322, 0.8, 1.8042),
        (-41.7816, 0.2, None),
        (110.8326, 2.3985, 1.92286),  # 20
        (-1243.0628, d21, None),
        (34.019, 10.6864, 1.59282),
        (-37.301, 0.8, 1.90366),
        (-63.6616, 1.554, None),
        (31.0017, 0.8753, 1.8042),  # 25
        (15.9071, 6.1139, 1.497),
        (33.4745, 5.6357, None),
        (-122.8934, 0.2, 1.5146),
        (-72.3046, 1.0, 1.48749),
        (-206.0011, d30, None),  # 30
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
