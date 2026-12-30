"""Zoom lens, 10 elements, 39 to 130 mm, f/4 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (2.61, 14.1, 9.015453),
    2: (10.0, 6.71, 30.397885),
    3: (15.08, 1.63, 70.742912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.1546e-05, 5.1059e-08, -3.494e-10, 0.0),
    14: (0.0, 4.7362e-05, 1.1196e-08, 1.1062e-09, -2.8054e-13),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-34.111, 1.39, 1.84666),  # 1
        (-44.661, 0.1, None),
        (43.033, 3.33, 1.48749),
        (-55.738, d4, None),
        (-16.794, 1.39, 1.7725),  # 5
        (19.932, 2.53, 1.80518),
        (45.311, 0.2, None),
        (21.168, 1.39, 1.69895),
        (12.359, 4.58, 1.58913),
        (-59.461, 0.2, None),  # 10
        (47.329, 3.46, 1.5924),
        (-19.305, 0.96, None),
        (0.0, d13, None),
        (-139.171, 2.56, 1.58547),
        (-39.233, 4.64, None),  # 15
        (-12.929, 1.49, 1.7725),
        (109.653, 0.3, None),
        (233.843, 1.98, 1.80518),
        (-137.665, d19, None),  # 19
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
