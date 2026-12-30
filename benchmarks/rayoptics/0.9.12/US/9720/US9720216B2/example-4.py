"""Zoom lens, 18 elements, 16.508 to 53.489 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.83  # no value depends on it

POSITIONS = {  # d5, d14, d25, d30
    1: (0.8, 19.778, 2.0, 3.962),
    2: (8.022, 7.29, 5.926, 7.143),
    3: (24.731, 0.707, 7.152, 16.541),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    6: (0.0, -1.6542763e-05, 3.1580754e-06, -1.0841097e-07, -7.0550768e-09, 2.3397196e-10, 1.4614498e-11, 3.746435e-13, -1.5085872e-14, -2.4538433e-15, -8.8199888e-17, 3.7889786e-18, 5.6209193e-19, -1.932898e-20),
    7: (-0.931799375, -2.1770307e-05, 2.0043438e-05, -4.4632949e-06, 5.5083629e-07, -1.94066e-08, -1.9396074e-09, 8.0745754e-11, 1.0933062e-11, 1.0514807e-13, -7.5718025e-14, -2.6708549e-15, 5.723064e-16, -1.6695622e-17),
    15: (0.0, 4.0916298e-06, -6.9760935e-06, 1.1908851e-06, -6.1917345e-08, -1.4260597e-09, 1.7101476e-10, -9.4409745e-12, 2.4503446e-12, -1.0307497e-13, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 2.3974903e-05, -5.1303813e-06, 8.6656166e-07, -2.3970256e-08, -4.1181719e-09, 1.4125246e-10, 2.2550236e-11, -4.4304671e-13, -8.9132478e-15, 0.0, 0.0, 0.0, 0.0),
    24: (0.0, -2.6668083e-05, 4.485358e-07, -1.8442559e-07, 3.3004366e-08, -1.1887222e-09, -2.3680588e-10, -5.9327223e-13, 3.1048661e-12, 1.2826795e-13, -6.6033389e-15, -3.3045541e-15, -4.1085542e-17, 2.1330614e-17),
    25: (0.0, 2.2688209e-05, -5.8731599e-06, 9.5151875e-07, -2.1896649e-08, -5.5312058e-09, -2.149671e-10, 4.5232924e-11, 3.0325523e-12, 8.4353665e-14, 3.4395677e-15, -3.8506298e-15, -4.8917476e-16, 5.3939655e-17),
}  # fmt: skip


def rows(d5, d14, d25, d30):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (69.44253, 1.81, 1.92286),  # 1
        (51.0485, 5.5, 1.755),
        (96.08722, 0.1, None),
        (51.06771, 6.281, 1.755),
        (159.70587, d5, None),  # 5
        (274.86998, 2.0, 1.85135),
        (13.50517, 8.25, None),
        (-44.35909, 1.01, 1.755),
        (21.39517, 4.243, 1.92286),
        (114.73962, 0.1, None),  # 10
        (42.34513, 4.5, 1.6134),
        (-39.60921, 1.28, None),
        (-23.13255, 1.0, 1.83481),
        (-56.31648, d14, None),
        (27.59432, 5.48, 1.68893),  # 15
        (-46.86702, 2.0, None),
        (0.0, 3.6, None),
        (-4504.29358, 1.01, 1.92286),
        (21.60058, 6.061, 1.497),
        (-22.93351, 1.0, None),  # 20
        (-32.68892, 3.51, 1.8061),
        (-15.99815, 0.8, 1.6134),
        (41.96404, 2.75, None),
        (20.89777, 5.401, 1.63246),
        (-33.31372, d25, None),  # 25
        (203.33391, 0.8, 1.6968),
        (21.29209, 2.492, None),
        (-308.14973, 0.81, 1.8),
        (66.23081, 2.2, 1.497),
        (-143.07733, d30, None),  # 30
        (283.28159, 3.0, 1.95906),
        (-77.29283, 19.353, None),
        (0.0, 0.35, 1.54763),
        (0.0, 0.7, 1.49784),
        (0.0, 0.517, None),  # 35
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
