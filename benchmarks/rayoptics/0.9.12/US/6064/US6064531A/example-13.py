"""Zoom lens, 7 elements, 27.9 to 72.4 mm, f/4.66 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.13, 7.891, 6.237258),
    2: (10.348, 1.109, 37.41392),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.324, -0.00029471, 1.5965e-06, -2.3751e-07, 1.1018e-08),
    12: (-0.6991, 9.9874e-05, 7.3384e-07, -1.1891e-08, 1.5639e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (12.517, 2.649, 1.72),  # 1
        (37.286, 1.16, None),
        (44.419, 1.0, 1.84666),
        (16.809, d4, None),
        (0.0, 0.641, None),  # 5
        (-10.337, 1.385, 1.755),
        (-29.356, 0.154, None),
        (19.843, 2.48, 1.48749),
        (-19.843, 0.453, None),
        (-76.923, 2.814, 1.56384),  # 10
        (-11.058, d11, None),
        (-13.957, 2.624, 1.72151),
        (-12.361, 1.462, None),
        (-9.785, 1.4, 1.6968),
        (-250.0, d15, None),  # 15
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
print(json.dumps(out))
