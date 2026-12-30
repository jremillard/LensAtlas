"""Zoom lens, 8 elements, 39.31 to 151.455 mm, f/4.86 to 12.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (2.083, 12.808, 7.152843),
    2: (9.645, 7.139, 22.520487),
    3: (17.737, 1.777, 59.923252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00012523, 7.7225e-08, 1.8848e-08, 7.1756e-10),
    13: (0.0, 1.3151e-05, 6.6619e-08, 1.9485e-09, -3.2093e-11),
    15: (0.0, 5.9816e-05, 5.9791e-07, -1.4345e-08, 1.1945e-10),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (16.401, 3.75, 1.497),  # 1
        (-43.684, 0.1, None),
        (-47.586, 1.15, 1.7725),
        (73.897, d4, None),
        (-27.378, 1.0, 1.8061),  # 5
        (143.026, 1.5, 1.68893),
        (-48.103, 1.0, None),
        (0.0, 3.0, None),
        (-282.131, 2.07, 1.48749),
        (-11.325, d10, None),  # 10
        (-27.436, 1.0, 1.788),
        (-138.706, 0.1, None),
        (2626.73, 2.78, 1.78472),
        (-37.978, 3.048, None),
        (-12.246, 1.12, 1.7725),  # 15
        (-101.546, d16, None),  # 16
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
