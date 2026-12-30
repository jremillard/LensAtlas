"""Zoom lens, 9 elements, 38.9 to 131 mm, f/5.02 to 13.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d16
    1: (1.7, 3.89423, 4.46489, 7.103509),
    2: (5.52766, 3.92395, 1.80147, 20.33928),
    3: (9.35963, 0.7, 0.95, 51.908426),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.1561e-06, 5.4935e-08, -6.675e-09, 2.2399e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    11: (0.0, 0.00018044, -4.3057e-06, 1.8028e-07, -2.6432e-09),
    12: (0.0, 0.00032466, -2.9739e-06, 1.3414e-07, -1.0713e-09),
    15: (0.0, 2.71e-05, 1.1157e-06, -9.0648e-09, 8.899e-11),
}  # fmt: skip


def rows(d4, d8, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (10.0913, 2.0, 1.48749),  # 1
        (-49.498, 0.1, None),
        (-45.7408, 1.0, 1.79952),
        (39.8705, d4, None),
        (94.4892, 1.35, 1.60562),  # 5
        (-10.7208, 0.8994, 1.7859),
        (-32.2467, 0.8223, None),
        (0.0, d8, None),
        (48.6685, 0.777, 1.7859),
        (11.6896, 4.7359, 1.57099),  # 10
        (-15.8138, d11, None),
        (-7.9539, 0.75, 1.7725),
        (-94.6627, 3.7, 1.74),
        (-16.602, 1.577, None),
        (-11.7913, 1.1, 1.7725),  # 15
        (-36.3246, d16, None),  # 16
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
