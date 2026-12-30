"""Zoom lens, 7 elements, 1 to 2.825 mm, f/2.88 to 5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d13, d15
    1: (1.467, 0.785, 0.489, 0.169142),
    2: (0.731, 1.563, 0.419, 0.168913),
    3: (0.24, 2.87, 0.285, 0.168673),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.171398, 0.0193059, -0.264773, 0.0768007),
    7: (0.0, -0.241569, -0.386951, 0.852781, -3.77382),
    8: (0.0, 0.106028, -0.173016, 0.0, 0.0),
    13: (0.0, 0.120524, -0.32664, 0.65005, -0.504031),
}  # fmt: skip


def rows(d5, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.071, 1.883),  # 1
        (0.9913, 0.013, 1.5342),
        (0.9135, 0.251, None),
        (1.4689, 0.157, 1.92286),
        (3.3286, d5, None),  # 5
        (0.0, 0.09, None),
        (0.9327, 0.201, 1.61881),
        (-2.3536, 0.086, None),
        (1.8722, 0.336, 1.834),
        (-0.761, 0.052, 1.71736),  # 10
        (0.5695, d11, None),
        (7.14, 0.201, 1.77377),
        (-2.4621, d13, None),
        (0.0, 0.103, 1.5168),
        (0.0, d15, None),  # 15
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
