"""Zoom lens, 22 elements, 28.855 to 72.7963 mm, f/2.9146 to 2.9109. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30, d35
    1: (0.5, 12.9226, 4.2776, 4.3714, 18.0798),
    2: (8.3771, 4.5468, 0.6209, 10.1862, 25.2443),
    3: (28.7168, 0.5, 0.5, 11.4227, 28.6339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.87977e-06, -1.03717e-09, 9.16126e-11, -4.16372e-13, 9.66541e-16),
    14: (0.0, -6.54452e-07, -2.33693e-10, -4.39359e-11, 1.05431e-13, 0.0),
    28: (0.0, -2.6745e-06, 2.95136e-08, -1.2503e-10, 6.99148e-13, 0.0),
    33: (0.0, 1.26908e-05, 1.44019e-08, 2.61421e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (207.5498, 0.8, 1.84666),  # 1
        (103.2613, 5.4524, 1.497),
        (-2007.531, 0.2, None),
        (53.0038, 6.3307, 1.59282),
        (196.7987, d5, None),  # 5
        (70.4062, 0.3, 1.5146),
        (57.1319, 1.0, 1.72916),
        (17.3739, 8.0567, None),
        (-39.1922, 0.8, 1.618),
        (23.7568, 4.6135, 1.90366),  # 10
        (-350.6325, 6.0068, None),
        (-18.1546, 0.8, 1.72916),
        (-27.1337, 0.2, 1.5146),
        (-27.1337, d14, None),
        (0.0, 1.0, None),  # 15
        (46.2428, 0.8, 2.001),
        (24.6614, 12.0, 1.497),
        (-18.2109, 0.8, 1.72916),
        (-43.1154, 0.2, None),
        (58.0584, 3.1904, 1.92286),  # 20
        (312.8281, d21, None),
        (62.1409, 10.5808, 1.59282),
        (-28.1289, 2.0754, 2.001),
        (-40.974, 0.2, None),
        (32.9464, 0.8, 2.001),  # 25
        (16.2394, 9.5, 1.56732),
        (-490.3985, 7.1218, None),
        (77.7354, 0.2, 1.5146),
        (70.5805, 0.8, 1.48749),
        (20.6466, d30, None),  # 30
        (49.0278, 6.4479, 1.48749),
        (-59.3545, 2.3878, None),
        (-25.2625, 0.2, 1.5146),
        (-30.0068, 1.0, 1.72916),
        (-96.0672, d35, None),  # 35
        (0.0, 2.5, 1.5168),
        (0.0, 1.0, None),  # 37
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
