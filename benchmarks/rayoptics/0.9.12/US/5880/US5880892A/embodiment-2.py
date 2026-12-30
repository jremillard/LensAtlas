"""Zoom lens, 8 elements, 38.803 to 110.5025 mm, f/4.07 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13, d15
    1: (2.6701, 14.0396, 0.6279, 6.2782),
    2: (8.6645, 7.2512, 9.0954, 13.9511),
    3: (14.7356, 1.7946, 23.3046, 28.7785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.3284e-05, -1.2577e-07, -2.3789e-10, 1.3228e-11),
    8: (0.0, 5.7157e-05, 5.6192e-07, -8.9851e-09, 4.4291e-11),
    10: (0.0, 4.8605e-05, 1.3267e-07, 2.2118e-10, 9.3828e-12),
}  # fmt: skip


def rows(d3, d9, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (41.623, 4.3953, 1.48749),  # 1
        (-69.0932, 1.507, 1.86074),
        (-136.2375, d3, None),
        (-19.4865, 1.2558, 1.7725),
        (67.5145, 2.5116, 1.53172),  # 5
        (-60.4669, 3.1395, None),
        (27.6463, 5.0233, 1.48749),
        (-14.3801, 1.8837, None),
        (0.0, d9, None),
        (-81.7577, 3.2651, 1.58518),  # 10
        (-43.0504, 5.473, None),
        (-11.892, 1.507, 1.7725),
        (-47.8351, d13, None),
        (-155.8237, 1.2558, 1.62041),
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
