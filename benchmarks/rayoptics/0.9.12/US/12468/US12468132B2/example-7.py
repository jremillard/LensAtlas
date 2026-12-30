"""Zoom lens, 20 elements, 27.22 to 183.61 mm, f/3.49 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24, d36
    1: (0.9998, 16.3023, 9.2205, 16.7938),
    2: (24.5915, 6.7787, 3.8323, 45.0036),
    3: (54.4017, 1.5449, 0.9888, 73.5282),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    6: (0.0, 5.1877887e-05, 6.5670426e-07, -9.9499668e-07, 6.5220992e-08, 7.1902265e-10, 4.7907508e-10, -8.3524058e-11, -3.4844914e-12, 1.1793441e-12, -5.2327471e-14, -1.9069886e-15, 1.9982285e-16, -4.1101368e-18),
    7: (0.0, 5.703216e-05, -2.9287919e-07, -5.1575089e-07, -1.6622123e-08, 1.2720389e-09, 1.6707789e-09, -1.3415373e-10, -6.5140834e-12, -5.102433e-13, 2.0360666e-13, -2.0496203e-15, -1.1783024e-15, 4.9619108e-17),
    15: (0.0, 1.7134069e-05, -2.527961e-05, 1.6326617e-05, -5.6067274e-06, 1.1016895e-06, -1.1798063e-07, 4.3471104e-09, 3.8183498e-10, -3.7210273e-11, -1.1944104e-12, 2.9439535e-13, -1.4423102e-14, 2.3767074e-16),
    16: (0.0, 1.1896888e-06, 7.805533e-07, -6.7261373e-08, -5.0009412e-08, 6.2986394e-09, 2.3514008e-09, -6.1085209e-10, 1.690835e-11, 9.3206438e-12, -1.2728207e-12, 6.2361398e-14, -7.2136846e-16, -2.05872e-17),
    28: (0.0, -3.3955976e-05, 1.1274565e-05, -4.3420571e-06, 1.2386666e-06, -2.7461856e-07, 4.4473735e-08, -4.775838e-09, 3.1176973e-10, -1.3199123e-11, 8.852789e-13, -9.0142326e-14, 4.9666166e-15, -1.0244251e-16),
    29: (0.0, -1.5249651e-05, 4.5174356e-06, -6.5937278e-07, -4.7392381e-08, 2.1737316e-08, -6.7476934e-10, -2.7182627e-10, 2.2461096e-11, -1.9445621e-13, 1.9203389e-13, -3.8923481e-14, 2.4841208e-15, -5.3990374e-17),
    30: (0.0, -6.9287301e-06, -4.2973757e-07, -7.6976844e-08, 2.3891788e-08, -5.3572276e-10, -3.7230339e-10, 5.4872335e-11, -3.9086131e-12, 1.3039265e-13, 6.8281587e-15, -1.1830366e-15, 6.0439716e-17, -1.1039294e-18),
    31: (0.0, 3.8362374e-06, 1.2002836e-07, -6.2756622e-08, -6.1862009e-11, 1.5770236e-09, -5.8959514e-11, -1.8861749e-11, 1.40747e-12, 6.4075572e-14, -6.3344389e-15, -3.3111279e-16, 3.9527993e-17, -9.2151824e-19),
}  # fmt: skip


def rows(d5, d13, d24, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (68.3456, 1.3162, 2.00069),  # 1
        (48.8445, 3.5186, 1.55032),
        (106.8906, 0.9998, None),
        (94.5686, 3.107, 1.7551),
        (5632.8687, d5, None),  # 5
        (165.5878, 1.178, 1.83481),
        (24.3971, 4.737, None),
        (-51.1304, 0.9998, 1.78787),
        (44.4537, 1.0, None),
        (34.9852, 3.8064, 1.82115),  # 10
        (-45.3969, 1.0002, None),
        (-28.4552, 0.9998, 1.72658),
        (92.5386, d13, None),
        (0.0, 1.5001, None),
        (31.576, 3.9074, 1.56864),  # 15
        (-181.9429, 0.9999, None),
        (35.9428, 3.5575, 1.497),
        (-223.6162, 1.0001, 2.00101),
        (104.165, 1.0, None),
        (25.0132, 0.9998, 1.83282),  # 20
        (16.0514, 7.1517, 1.48749),
        (-75.0865, 1.0, None),
        (-36.8829, 1.0002, 1.6921),
        (92.5905, d24, None),
        (35.1963, 4.65, 1.4586),  # 25
        (-52.2763, 1.0002, 1.99064),
        (1034.9395, 1.1261, None),
        (-109.2029, 1.5763, 1.81302),
        (-55.288, 4.2752, None),
        (32.3701, 8.5104, 1.61953),  # 30
        (-39.0916, 1.0001, None),
        (52.914, 3.2925, 1.95928),
        (-345.1503, 1.01, 1.76154),
        (19.7524, 14.5739, None),
        (-30.0149, 1.0002, 1.73014),  # 35
        (-73.1071, d36, None),  # 36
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
