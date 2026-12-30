"""Zoom lens, 18 elements, 18.78 to 77.96 mm, f/2.75 to 4.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.94  # no value depends on it

POSITIONS = {  # d6, d14, d21, d25, d35
    1: (1.719, 12.303, 5.535, 1.503, 2.601308),
    2: (14.295, 5.896, 2.242, 15.272, 2.601368),
    3: (22.456, 0.8, 0.9, 38.417, 2.60177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 9.997391e-06, -9.4151286e-08, 1.5226578e-09, -8.8522992e-12, 2.4101655e-14),
    24: (0.0, -6.6535205e-05, -3.0028464e-07, -3.8681142e-10, -1.7886777e-11, 1.0706239e-13),
    25: (0.0, -1.9933886e-05, -7.5128003e-08, -2.6300084e-09, 5.9431474e-12, 4.5458882e-14),
    33: (0.0, -4.4927397e-06, -5.8238101e-08, 2.1826259e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d21, d25, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (249.528, 2.0, 1.8335),  # 1
        (84.301, 0.01, 1.514),
        (84.301, 5.8, 1.618),
        (-730.183, 0.1, None),
        (36.621, 5.3, 1.6968),  # 5
        (107.289, d6, None),
        (64.416, 0.95, 1.85),
        (13.085, 5.115, None),
        (-28.691, 0.95, 1.7725),
        (40.006, 0.1, None),  # 10
        (25.888, 3.526, 1.75),
        (-25.764, 1.291, None),
        (-15.956, 0.95, 1.7545),
        (-54.247, d14, None),
        (0.0, 0.9, None),  # 15
        (23.71, 3.752, 1.51823),
        (-27.162, 0.1, None),
        (32.684, 2.258, 1.51823),
        (-78.545, 1.8, None),
        (-19.487, 0.95, 1.7552),  # 20
        (2373.831, d21, None),
        (26.771, 5.3, 1.5168),
        (-21.298, 0.741, None),
        (49.483, 1.906, 1.7745),
        (19.178, d25, None),  # 25
        (25.497, 3.122, 1.84666),
        (31.844, 1.483, None),
        (35.222, 5.517, 1.80518),
        (15.593, 0.01, 1.514),
        (15.593, 3.626, 1.48749),  # 30
        (21.284, 1.955, None),
        (30.888, 9.939, 1.48749),
        (106.732, 1.651, None),
        (0.0, 3.2, 1.5168),
        (0.0, d35, None),  # 35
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
