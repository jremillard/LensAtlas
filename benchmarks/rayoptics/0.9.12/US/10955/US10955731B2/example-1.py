"""Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.05  # no value depends on it

POSITIONS = {  # d28, d30, d41
    1: (2.4044, 2.58, 0.4),
    2: (1.0863, 2.995, 1.303),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.588485309, 0.0580144623, -0.0130172308, 0.000948694342, 0.000949648797, -0.000490418674, 6.64281236e-05, 1.70286164e-05, -6.12543675e-06, 1.28126795e-07, 1.79154417e-07, -1.90626245e-08, -2.17463521e-09, 4.39245344e-10, 3.4490964e-12, -4.32556851e-12, 1.45963093e-13, 1.61253971e-14, -9.09523883e-16),
    2: (-3.67069029, 0.0620189624, -0.0228104869, 0.00647938847, -0.000440369971, -0.000267652006, -4.02834763e-05, 5.45925049e-05, -5.06072745e-06, -2.75955188e-06, 4.40168978e-07, 7.33322706e-08, -1.52138561e-08, -1.14932546e-09, 2.87686403e-10, 9.84911065e-12, -2.9051627e-12, -3.76713714e-14, 1.25705812e-14),
    23: (-3.16710178, 0.0, 0.00741372713, -0.00697790017, 0.00336188936, 0.000229165125, -0.000831663692, 0.00013874618, 0.000109827462, -3.84449107e-05, -4.87132704e-06, 3.61614874e-06, -9.41126971e-08, -1.61630961e-07, 1.50078312e-08, 3.5426604e-09, -4.69612379e-10, -3.08935482e-11, 4.99166058e-12),
    24: (-2.594149, 0.0, 0.00649436894, -0.00440306962, 0.00101287937, 0.00110786608, -0.00067003903, -6.87254981e-05, 0.00013003118, -1.65722432e-05, -1.01035495e-05, 2.61248502e-06, 3.14921349e-07, -1.50947685e-07, 5.46025075e-10, 4.05254384e-09, -2.46243709e-10, -4.25149287e-11, 3.98713891e-12),
    27: (-1.0, 0.0, -0.000466319123, 0.000174434014, 9.34045911e-06, -5.20218194e-05, 8.31727162e-06, 1.83302991e-06, -4.45787223e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    28: (-1.0, 0.0, -0.000299290155, 0.000122129647, 1.12309083e-05, -3.44676644e-05, 5.07033633e-06, 1.17237555e-06, -2.58539659e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d28, d30, d41):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-4.1545, 0.7999, 1.53158),  # 1
        (-10.6553, 0.56, None),
        (9.1859, 0.36, 1.7725),
        (5.0305, 1.0131, None),
        (7.4758, 0.26, 1.84666),  # 5
        (3.9905, 1.2632, None),
        (10.3971, 0.22, 1.713),
        (3.2212, 3.0822, None),
        (-4.3318, 1.0998, 1.48749),
        (-15.4301, 0.209, None),  # 10
        (-7.8593, 1.4941, 1.51742),
        (-5.6609, 0.5386, None),
        (13.8954, 0.8753, 1.8061),
        (-102.4289, 2.9835, None),
        (42.9097, 0.5993, 1.7495),  # 15
        (-18.59, 8.1862, None),
        (10.5567, 2.5084, 1.497),
        (-5.761, 0.282, 1.84666),
        (-13.0118, 0.0722, None),
        (0.0, 0.28, 1.84666),  # 20
        (5.975, 3.1496, 1.497),
        (-8.5088, 0.2737, None),
        (-4.8146, 0.68, 1.51007),
        (-4.2455, 6.0218, None),
        (10.8969, 1.5566, 1.80518),  # 25
        (46.3502, 16.9523, None),
        (-5.2628, 0.6999, 1.51007),
        (-5.6967, d28, None),
        (8.6244, 0.9926, 1.7725),
        (270.4297, d30, None),  # 30
        (22.0413, 0.2, 1.84666),
        (4.4142, 0.9776, 1.5168),
        (-33.1623, 0.9953, None),
        (18.0318, 0.538, 1.80518),
        (-36.5595, 1.0531, None),  # 35
        (0.0, 2.7843, None),
        (-3.6089, 0.2, 1.7725),
        (5.4293, 1.3198, 1.497),
        (-5.4293, 0.5908, None),
        (32.4635, 1.669, 1.497),  # 40
        (-4.5285, d41, None),
        (27.8016, 0.7396, 1.84666),
        (-27.8016, 2.5446, None),
        (0.0, 5.2096, 1.51633),
        (0.0, 0.0, None),  # 45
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
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
