"""Zoom lens, 9 elements, 56.8 to 193.99 mm, f/4.6 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d19
    1: (4.69, 43.52, 12.69, 49.39),
    2: (46.53, 18.26, 14.08, 73.26),
    3: (61.19, 1.12, 31.22, 73.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.7083e-06, 1.43692e-09, 9.1433e-12, -5.40331e-14, 1.16225e-16),
    4: (0.0, -3.26177e-06, 2.14456e-09, 7.19662e-12, -6.00382e-14, 1.56913e-16),
    13: (0.0, -1.07966e-05, 7.74767e-09, -2.42652e-10, 3.30575e-12, -8.72318e-15),
    14: (0.0, -1.68989e-07, 1.44393e-08, -1.76479e-10, 3.17738e-12, -8.64489e-15),
}  # fmt: skip


def rows(d4, d7, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (75.553, 2.71, 1.48749),  # 1
        (1380.13, 0.15, None),
        (58.967, 2.95, 1.6308),
        (46.989, d4, None),
        (-53.721, 0.8, 1.71999),  # 5
        (28.833, 2.33, 2.00069),
        (60.4, d7, None),
        (0.0, 2.06, None),
        (27.645, 6.31, 1.497),
        (-48.02, 1.0, 1.92119),  # 10
        (-115.545, 9.43, None),
        (0.0, 0.57, None),
        (107.444, 3.81, 1.5311),
        (-139.786, d14, None),
        (-99.127, 1.84, 2.00069),  # 15
        (-34.041, 2.54, None),
        (-28.639, 0.7, 1.8061),
        (528.798, 4.0, None),
        (0.0, d19, None),  # 19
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
# From surface 18, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[17:-1])
print(json.dumps(out))
