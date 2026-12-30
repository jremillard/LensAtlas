"""Zoom lens, 8 elements, 39.768 to 131.578 mm, f/5.48 to 15.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (9.5307, 8.563),
    2: (3.7609, 34.843),
    3: (0.95, 77.201),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 0.00027907, 6.8624e-07, 6.8718e-08, 8.8697e-10),
    11: (0.0, 0.00076875, -1.6229e-05, 2.1758e-07, -7.9528e-10),
    13: (-58.6725, -0.00077189, 7.9895e-06, 7.2891e-08, -1.8624e-09),
    14: (0.0, -0.00033632, -5.5749e-07, 8.7051e-08, -8.1132e-10),
    15: (0.0, -2.1892e-05, -1.1898e-07, 1.2703e-08, 1.7994e-10),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-10.9549, 0.6, 1.78763),  # 1
        (-20.5621, 0.2, None),
        (11.8364, 2.7, 1.497),
        (-11.2818, 0.284, None),
        (-10.081, 0.77, 1.603),  # 5
        (-13.2539, 0.7774, None),
        (0.0, 0.6, None),
        (63.4406, 0.777, 1.741),
        (12.6523, 2.9298, 1.53996),
        (-271.028, d10, None),  # 10
        (-17.4795, 1.2929, 1.7859),
        (-43.2034, 0.5599, None),
        (48.3374, 3.6, 1.84666),
        (-62.1058, 3.7829, None),
        (-9.2296, 1.5412, 1.7725),  # 15
        (-30.6787, d16, None),  # 16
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
