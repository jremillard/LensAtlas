"""Zoom lens, 6 elements, 6.421 to 18.472 mm, f/3.069 to 5.436. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.672, 5.505, 1.936),
    2: (4.621, 5.064, 5.938),
    3: (0.61, 6.622, 9.405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.0004994, -2.5928e-05, 1.7005e-06, -1.0924e-07),
    6: (0.0, -0.00029274, 9.8595e-06, 5.8581e-07, 0.0),
    9: (0.0, 0.0034083, 0.00031904, -3.6228e-05, 7.8849e-06),
    10: (-9.0, -0.00087688, 0.00012335, -3.0872e-05, 2.5343e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-33.263, 1.0, 1.883),  # 1
        (5.599, 1.045, None),
        (14.498, 1.9, 1.79491),
        (-33.379, d4, None),
        (0.0, 0.0, None),  # 5
        (4.252, 2.3, 1.58913),
        (-11.529, 0.7, 1.90366),
        (19.276, 2.4, 1.497),
        (-17.629, d9, None),
        (-11.47, 1.0, 1.6935),  # 10
        (-27.549, d11, None),
        (0.0, 0.86, 1.53996),
        (0.0, 0.27, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.68, None),  # 15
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
