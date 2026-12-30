"""Zoom lens, 12 elements, 12.2 to 40.7 mm, f/1.9 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.61  # no value depends on it

POSITIONS = {  # d3, d9, d19, d21, d23, d25
    1: (0.824, 19.217, 2.015, 4.966, 8.65, 2.537248),
    2: (7.259, 6.624, 6.335, 12.657, 3.8, 2.537332),
    3: (20.119, 2.015, 2.952, 25.303, 3.114, 2.539225),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -2.244e-05, 2.093e-08, 1.088e-09, -7.741e-12, 1.64e-14),
    5: (-0.043, -5.462e-05, -1.346e-07, -7.444e-09, 1.18e-10, -8.246e-13),
    11: (0.121, -3.99e-05, -1.142e-07, 0.0, 0.0, 0.0),
    12: (0.0, -7.117e-06, 1.245e-07, 0.0, 0.0, 0.0),
    18: (0.0, -4.823e-05, 1.325e-07, 0.0, 0.0, 0.0),
    19: (0.0, 1.58e-05, -6.115e-08, 0.0, 0.0, 0.0),
    22: (0.0, -8.61e-06, 9.38e-08, -5.728e-10, 1.509e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (36.635, 1.074, 1.946),  # 1
        (28.013, 5.372, 1.804),
        (114.144, d3, None),
        (87.223, 1.074, 1.8514),
        (11.136, 6.849, None),  # 5
        (-42.8, 0.672, 1.6968),
        (58.836, 0.134, None),
        (29.612, 2.552, 2.0027),
        (677.09, d9, None),
        (0.0, 1.343, None),  # 10
        (14.44, 3.76, 1.7433),
        (-172.482, 0.134, None),
        (13.667, 2.283, 1.795),
        (9.434, 3.358, None),
        (-17.037, 0.672, 1.7552),  # 15
        (13.246, 3.492, 1.497),
        (-55.668, 0.134, None),
        (28.527, 3.358, 1.7725),
        (-16.687, d19, None),
        (-131.12, 0.806, 1.603),  # 20
        (32.989, d21, None),
        (25.536, 4.029, 1.6935),
        (277.466, d23, None),
        (0.0, 1.35, 1.5168),
        (0.0, d25, None),  # 25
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
