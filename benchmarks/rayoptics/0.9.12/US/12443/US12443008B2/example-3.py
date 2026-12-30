"""Projection lens, 10 elements, 8.308 mm, f/2.007. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.15602, 0.000640257, 0.00111405, -0.000128849, 3.26299e-06, 2.08804e-07, -2.84616e-09, -5.29625e-10, -1.35786e-11, 3.44014e-13, 6.65677e-14, 4.90515e-15, -1.16959e-16, -1.16608e-17, -4.93436e-19, 6.43046e-21, -1.9865e-21, 4.34294e-22, -1.36475e-23),
    2: (-100.0, 0.000774472, 0.000653746, -6.97719e-05, 8.27625e-06, -4.90677e-07, -5.37025e-08, 1.92986e-09, 5.52705e-10, 9.63839e-12, -5.44902e-13, -2.07361e-13, -2.78221e-14, -2.17324e-16, 1.54783e-16, 3.06011e-17, -1.06748e-18, -1.85121e-19, 8.10758e-21),
    8: (0.0, 0.0, -0.000190495, 0.0, 4.33667e-07, 0.0, -1.72697e-08, 0.0, 1.48432e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.000243398, 0.0, 6.75888e-07, 0.0, -1.99474e-08, 0.0, 8.07157e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, 0.000129412, 0.0, 1.07961e-06, 0.0, -8.01e-09, 0.0, -2.79684e-11, 0.0, 1.14647e-13, 0.0, -4.11745e-25, 0.0, -1.25432e-26, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 0.000255028, 0.0, 2.08912e-06, 0.0, -1.01165e-08, 0.0, -1.11638e-10, 0.0, 5.55728e-13, 0.0, -1.99782e-23, 0.0, -1.31283e-26, 0.0, 0.0, 0.0, 0.0),
    18: (-0.162095, 0.0, 0.000391706, 0.0, -8.81038e-07, 0.0, 1.06482e-09, 0.0, -1.0894e-12, 0.0, 1.16815e-13, 0.0, -5.51265e-16, 0.0, 2.7057e-26, 0.0, 0.0, 0.0, 0.0),
    19: (-0.485731, 0.0, 0.000285197, 0.0, -1.59722e-07, 0.0, -3.51759e-09, 0.0, 9.60172e-12, 0.0, 7.44323e-14, 0.0, -5.92858e-16, 0.0, -1.6963e-26, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.02, 2.072, 1.5365),  # 1
    (-33.75, 4.102, None),
    (68.89, 1.5, 1.8348),
    (12.07, 19.186, None),
    (47.56, 3.786, 1.8697),  # 5
    (-57.07, 0.50041, None),
    (0.0, 0.885, None),
    (-916.94, 2.0, 1.5163),
    (-272.61, 5.811, None),
    (24.2, 1.242, 1.6034),  # 10
    (10.47, 7.998, 1.497),
    (-10.51, 1.2, 1.9037),
    (72.7, 0.348, None),
    (328.27, 2.929, 1.5365),
    (-19.18, 0.2, None),  # 15
    (53.28, 8.705, 1.497),
    (-14.52, 0.2, None),
    (-11.86, 2.336, 1.5365),
    (-11.61, 0.2, None),
    (0.0, 23.93, 1.5168),  # 20
    (0.0, 5.03, None),
    (0.0, -0.03, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 19, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[18:-1])
print(json.dumps(out))
