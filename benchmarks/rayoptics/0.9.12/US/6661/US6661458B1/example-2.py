"""Zoom lens, 13 elements, 18.5 to 53.5 mm, f/2.81 to 3.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d13, d20, d26
    1: (1.0, 14.1294, 1.5282, 32.33222),
    2: (12.8541, 5.5434, 0.8171, 42.366067),
    3: (15.353, 0.6, 0.2548, 54.832036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, 2.339e-05, -2.85795e-08, 7.18675e-11, 5.36999e-13),
    17: (-3.02773, -1.03541e-05, -8.91353e-08, -4.8565e-10, -1.89977e-12),
    24: (-8.0, 4.89123e-05, 4.14514e-08, -4.65015e-10, 3.92644e-12),
}  # fmt: skip


def rows(d6, d13, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (142.7389, 2.3, 1.84666),  # 1
        (69.4007, 1.0, None),
        (81.783, 5.4044, 1.497),
        (-240.7085, 0.15, None),
        (31.5808, 6.6647, 1.48749),  # 5
        (225.9348, d6, None),
        (255.1775, 1.0, 1.6779),
        (13.4766, 7.4169, None),
        (-18.6935, 1.0, 1.651),
        (20.1134, 5.5, 1.76182),  # 10
        (-41.7043, 2.0936, None),
        (-13.6212, 1.2, 1.6968),
        (-19.0972, d13, None),
        (0.0, 0.15, None),
        (18.3444, 4.5, 1.48749),  # 15
        (-59.4498, 2.6406, None),
        (35.136, 1.8617, 1.48749),
        (72.7417, 1.4824, None),
        (-29.313, 1.2, 1.72825),
        (82.3092, d20, None),  # 20
        (29.101, 4.0, 1.71299),
        (-30.9717, 2.3761, None),
        (-32.8057, 1.2, 1.834),
        (296.9783, 2.5266, None),
        (-1240.351, 3.5, 1.48749),  # 25
        (-22.6039, d26, None),  # 26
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
