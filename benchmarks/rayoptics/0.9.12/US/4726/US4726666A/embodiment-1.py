"""Zoom lens, 8 elements, 36.22 to 68.38 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (31.43, 38.561048),
    2: (13.0, 46.956261),
    3: (0.8, 57.44247),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (11.913, -5.34554e-06, 1.29474e-07, 4.79449e-09, -2.38673e-11, -1.51968e-12),
    16: (-10.3895, 1.45718e-05, 2.65472e-07, -2.35655e-09, 2.41081e-10, -3.72472e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (106.815, 1.4, 1.72342),  # 1
        (25.457, 3.8, None),
        (77.143, 1.4, 1.8061),
        (37.32, 3.84, None),
        (32.607, 3.35, 1.80518),  # 5
        (81.207, d6, None),
        (17.614, 4.4, 1.60311),
        (340.552, 2.6, None),
        (16.306, 2.15, 1.60311),
        (27.182, 1.26, None),  # 10
        (0.0, 2.61, 1.80518),
        (13.395, 1.81, None),
        (18.812, 2.2, 1.72825),
        (79.989, 2.32, None),
        (-39.999, 1.5, 1.492),  # 15
        (-46.261, d16, None),  # 16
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
