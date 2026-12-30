"""Zoom lens for a digital camera, 14 elements, 9.24 to 69.0818 mm, f/2.88 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27
    1: (1.664, 14.9508, 4.1931, 19.0092),
    2: (12.6396, 5.2294, 1.137, 31.8223),
    3: (23.3546, 1.2, 0.5, 36.5596),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 4.7617e-06, -4.6171e-07, 1.1942e-08, -5.6946e-11),
    22: (9.9633, -0.00021372, 9.9701e-08, 3.6294e-09, -5.3913e-11),
}  # fmt: skip


def rows(d5, d14, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (58.1774, 1.1, 1.84666),  # 1
        (32.3102, 4.85, 1.6935),
        (-1100.307, 0.1, None),
        (31.3882, 3.0, 1.497),
        (101.4717, d5, None),  # 5
        (49.8292, 0.15, 1.55281),
        (40.9329, 0.8, 1.83481),
        (8.7597, 3.3, None),
        (-17.9739, 0.8, 1.755),
        (38.2993, 0.1, None),  # 10
        (16.0444, 3.0, 1.84666),
        (-23.2486, 0.5, None),
        (-13.2328, 0.8, 1.755),
        (49.6952, d14, None),
        (0.0, 0.5, None),  # 15
        (18.1909, 1.9, 1.603),
        (-51.1289, 0.1, None),
        (14.6261, 1.75, 1.497),
        (68.3896, 0.45, None),
        (-36.0893, 0.8, 1.76182),  # 20
        (69.301, d21, None),
        (106.1688, 1.75, 1.58913),
        (-21.4784, 2.0, None),
        (-106.255, 0.8, 1.834),
        (23.9421, 0.5, None),  # 25
        (51.6969, 2.75, 1.48749),
        (-11.8754, d27, None),  # 27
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
