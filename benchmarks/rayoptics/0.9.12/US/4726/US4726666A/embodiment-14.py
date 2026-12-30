"""Zoom lens for a 35 mm camera, 8 elements, 36.01 to 68.3 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (31.5, 38.69),
    2: (13.5, 46.75),
    3: (0.8, 57.53),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-7.08017, 2.3722e-06, 4.95365e-07, 2.42526e-07, 5.175e-08, 7.69999e-09, 8.54876e-10, 5.79117e-11, -3.03218e-12, -2.09939e-12),
    14: (-14.7504, 1.55122e-05, 4.61279e-06, 6.24686e-07, 6.60123e-08, 5.75887e-09, 3.97177e-10, 1.78704e-11, 7.01305e-14, -1.28603e-15),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (92.036, 1.5, 1.70154),  # 1
        (25.402, 2.8, None),
        (46.287, 1.4, 1.7725),
        (30.496, 4.9, None),
        (28.093, 2.9, 1.80518),  # 5
        (45.282, d6, None),
        (17.776, 4.8, 1.60311),
        (227.43, 2.4, None),
        (17.171, 3.2, 1.51823),
        (45.402, 1.0, None),  # 10
        (-568.314, 2.6, 1.80518),
        (16.588, 3.2, None),
        (-21.963, 1.5, 1.492),
        (-25.079, 0.2, None),
        (24.608, 2.0, 1.68893),  # 15
        (70.462, d16, None),  # 16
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
