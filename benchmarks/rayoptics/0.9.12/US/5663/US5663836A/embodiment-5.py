"""Zoom lens, 4 elements, 28 to 60 mm, f/4.6 to 6.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9
    1: (34.863, 37.7),
    2: (17.308, 46.5),
    3: (5.335, 59.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0227, 8.9503e-06, -2.2491e-08, 2.2777e-11, 0.0),
    2: (-0.154, 5.9062e-06, 2.1591e-08, -2.2459e-10, 0.0),
    6: (0.2248, -2.6776e-05, 1.6761e-07, -7.9024e-09, 6.4742e-11),
    8: (0.6355, -0.00013223, -1.1823e-06, 3.0622e-09, -3.5826e-10),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (122.782, 1.8, 1.70154),  # 1
        (16.302, 6.78, None),
        (22.211, 3.4, 1.80518),
        (34.082, d4, None),
        (0.0, 1.0, None),  # 5
        (11.702, 11.99, 1.497),
        (-141.307, 1.12, None),
        (-67.225, 1.75, 1.72151),
        (54.919, d9, None),  # 9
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
