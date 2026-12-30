"""Zoom projection lens, 11 elements, 16.76 to 26.74 mm, f/2.08 to 2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (19.57, 0.5, 33.5, -0.4519846),
    2: (9.83, 1.76, 38.89, -0.5524745),
    3: (2.21, 3.9, 44.87, -0.688624),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-35.4308247, 0.001781597, -0.0012370595, 0.00040232455, -5.434721e-05, 1.5845647e-06, 3.3483656e-07, -2.6066787e-08, -5.8327006e-10, 7.6380981e-11),
    15: (-462.9192592, 0.0016092469, -0.0013607082, 0.00044927065, -5.060132e-05, 4.4295824e-08, 2.9155911e-07, 1.7407963e-08, -5.0695225e-09, 2.2420346e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (56.854, 6.31, 1.5168),  # 1
        (525.655, 0.5, None),
        (35.695, 1.6, 1.62041),
        (18.613, 6.79, None),
        (-369.167, 1.46, 1.7495),  # 5
        (23.676, 2.94, None),
        (126.95, 4.21, 1.80518),
        (-41.969, 1.31, 1.60311),
        (38.262, d9, None),
        (62.34, 3.63, 1.7725),  # 10
        (-111.023, 22.73, None),
        (29.991, 4.69, 1.58913),
        (-35.3, d13, None),
        (-25.787, 1.5, 1.68893),
        (-48.559, 2.31, None),  # 15
        (-21.568, 1.2, 1.8061),
        (70.507, 0.78, None),
        (-797.789, 2.91, 1.56883),
        (-40.313, 0.2, None),
        (151.74, 5.34, 1.62299),  # 20
        (-19.014, d21, None),
        (0.0, 3.0, None),
        (0.0, d23, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
