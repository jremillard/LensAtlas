"""Zoom lens, 11 elements, 5.23 to 49.87 mm, f/1.68 to 2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21
    1: (0.48, 20.42, 5.302, 4.0, 0.877706),
    2: (14.787, 6.113, 1.514, 7.788, 0.877529),
    3: (18.602, 2.298, 5.366, 3.936, 0.877319),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.580477, -4.67515e-05, -9.60256e-05, 7.17586e-06, -2.78379e-06, -1.68451e-06, 8.8239e-07, -1.53509e-07, 7.95386e-09),
    15: (-0.083924, -0.00023336, 0.000312605, -6.67354e-05, 8.84521e-06, -5.59827e-06, 2.38151e-06, -4.26365e-07, 2.59202e-08),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (56.8516, 1.11, 1.84666),  # 1
        (24.8838, 5.55, 1.497),
        (-63.8774, 0.1, None),
        (21.1367, 3.11, 1.67003),
        (79.9995, d5, None),  # 5
        (67.5283, 0.67, 1.804),
        (7.3506, 2.78, None),
        (-9.4119, 0.65, 1.8061),
        (9.4119, 2.5, 1.92286),
        (-40.0974, d10, None),  # 10
        (11.3115, 4.592, 1.48749),
        (-11.3115, 2.287, 1.834),
        (-32.5901, d13, None),
        (12.3065, 4.584, 1.58913),
        (-23.5061, 0.857, None),  # 15
        (0.0, 3.88, 1.72825),
        (7.2979, 0.2, None),
        (8.5135, 3.43, 1.51633),
        (-30.538, d19, None),
        (0.0, 4.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
