"""Zoom lens, 13 elements, 24.7 to 116.998 mm, f/3.81 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23
    1: (47.9962, 0.8807, 19.6307, 37.934383),
    2: (17.2434, 8.3246, 11.4171, 56.413863),
    3: (0.882, 27.0244, 0.9108, 93.569936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.887e-06, -6.719e-09, 1.4e-12, -1.32e-14),
    21: (0.0, 1.593e-05, 1.829e-08, -1.448e-11, 1.429e-13),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-201.6716, 1.7, 1.744),  # 1
        (26.9346, 4.8095, None),
        (50.6776, 6.5, 1.80518),
        (-208.1603, 1.5, 1.62041),
        (39.5855, d5, None),  # 5
        (38.8378, 1.0, 1.80518),
        (26.9488, 5.4843, 1.48749),
        (-319.9544, 0.1, None),
        (41.017, 6.6185, 1.48749),
        (-37.0346, 1.0, 1.8306),  # 10
        (-133.8048, 0.1, None),
        (42.6802, 3.8492, 1.62041),
        (-375.5904, d13, None),
        (0.0, 1.5, None),
        (-107.5493, 3.027, 1.7552),  # 15
        (-25.665, 1.0, 1.51454),
        (56.8089, 1.6638, None),
        (-60.2616, 1.0, 1.744),
        (417.0931, d19, None),
        (50.0836, 4.23, 1.48749),  # 20
        (-35.444, 0.8, None),
        (-30.7404, 1.0, 1.80518),
        (-52.3046, d23, None),  # 23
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
