"""Zoom lens, 9 elements, 4.33 to 10.19 mm, f/2.67 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (10.82, 1.44, 3.25, 1.000171),
    2: (5.24, 5.66, 2.889, 1.000279),
    3: (1.4, 11.33, 2.748, 1.000413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.0017848, 2.57794e-06, -1.85124e-05, 2.70432e-06, -2.2054e-07, 4.63624e-09, 3.18005e-10, -1.58854e-11),
    8: (0.0, -0.000295071, -3.13869e-05, 5.35642e-06, -4.09858e-07, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -0.000331876, 2.64955e-05, -1.9949e-06, 5.74717e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (53.342, 1.03, 1.7725),  # 1
        (8.037, 0.73, None),
        (13.775, 1.0, 1.7433),
        (4.214, 1.45, None),
        (8.951, 1.99, 1.74077),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (5.685, 3.04, 1.8061),
        (-12.982, 0.8, 1.84666),
        (5.15, 0.35, None),  # 10
        (12.099, 1.66, 1.497),
        (-12.099, 0.12, None),
        (-71.229, 1.3, 1.497),
        (-14.821, d14, None),
        (10.924, 1.81, 1.497),  # 15
        (273.119, d16, None),
        (0.0, 3.25, 1.5168),
        (0.0, d18, None),  # 18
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
