"""Zoom lens, 6 elements, 39.14 to 131.01 mm, f/4.8 to 11.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.395, 17.061, 8.500721),
    2: (11.453, 8.494, 33.963472),
    3: (19.236, 2.358, 87.193745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.20357, -1.43712e-06, -6.25696e-08, 1.19722e-09, -1.00521e-11),
    7: (-1.61299, 5.07692e-06, 2.24129e-06, -1.12258e-07, 2.50172e-09),
    9: (-0.22677, 4.73076e-05, -1.82532e-06, 1.07814e-07, -2.25959e-09),
    11: (-0.45924, -4.74635e-05, 1.03391e-07, -1.11913e-09, 2.86572e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (23.936, 4.64, 1.84666),  # 1
        (17.482, 0.1, None),
        (11.704, 2.657, 1.51742),
        (17.834, d4, None),
        (0.0, 1.665, None),  # 5
        (-10.533, 2.79, 1.834),
        (-18.674, 0.1, None),
        (37.144, 3.252, 1.48749),
        (-11.07, d9, None),
        (-24.569, 3.627, 1.68893),  # 10
        (-17.249, 0.8, None),
        (-14.586, 1.6, 1.62041),
        (161.088, d13, None),  # 13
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
