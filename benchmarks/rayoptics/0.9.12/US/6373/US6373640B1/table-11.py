"""Zoom lens of a digital camera with filter plates and a field lens, f = 6.48 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (15.0264, 14.3918, 0.9837),
    2: (4.683, 19.902, 0.9414),
    3: (0.1952, 26.6149, 0.9171),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000419, 2.3388e-05, -6.3827e-07, 5.2304e-08),
    4: (0.0, -0.000214, 4.1433e-05, -1.3688e-06, 8.5189e-08),
    5: (0.0, 0.001265, 1.0913e-05, 1.4144e-07, 1.3214e-08),
    6: (0.0, 0.000892, -3.3345e-05, 1.0561e-06, -3.2621e-08),
    10: (0.0, -0.000973, -4.3581e-05, -3.7466e-07, 1.9466e-07),
    11: (-1.0, -0.000564, -6.266e-05, -1.4575e-06, 1.907e-07),
    12: (0.0, -0.000744, -2.8429e-05, -5.7369e-07, 6.9789e-08),
    13: (0.0, 0.000151, 6.0152e-06, 1.5846e-06, -3.2143e-08),
    16: (0.0, -0.000938, -1.0709e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (26.544055, 0.9, 1.622861),  # 1
        (5.460716, 1.7, None),
        (17.593077, 2.3, 1.590088),
        (-19.036559, 1.0, None),
        (-6.0461, 0.9, 1.492067),  # 5
        (-20.822267, d6, None),
        (0.0, 1.183557, None),
        (8.79908, 1.955184, 1.518721),
        (256.496333, 1.929345, None),
        (-11.70029, 0.736296, 1.590088),  # 10
        (10.699288, 0.280512, None),
        (8.786224, 2.1, 1.492067),
        (-6.281592, d13, None),
        (0.0, 1.0, 1.524582),
        (0.0, 0.0, None),  # 15
        (52.250817, 0.7, 1.590088),
        (0.0, 0.0, None),
        (0.0, 0.55, 1.524582),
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
