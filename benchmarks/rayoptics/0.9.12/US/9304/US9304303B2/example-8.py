"""Zoom lens, 13 elements, 3.96 to 135.24 mm, f/3.11 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (0.6, 37.763, 5.278, 4.808, 2.507207),
    2: (24.917, 12.07, 8.518, 16.773, 2.514105),
    3: (45.243, 1.837, 16.583, 18.56, 2.505888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00081577446, 2.9515896e-05, -5.2806794e-07, 3.2242657e-09),
    9: (0.0, -0.0008139701, 3.3215788e-05, -6.5385166e-07, 5.1167455e-09),
    13: (0.0192, -0.00016055191, -3.506134e-06, 5.2149723e-08, -3.4150813e-09),
    14: (0.0, 3.1171734e-05, -1.9424587e-06, 4.5827221e-08, -3.1161108e-09),
    23: (0.0, -1.2118886e-05, 7.4955612e-06, -3.1696535e-06, 7.7455297e-08),
    24: (0.0, 0.00030787651, -8.9968884e-06, -3.119666e-06, 8.483721e-08),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (84.133, 1.4, 1.91082),  # 1
        (38.068, 5.492, 1.497),
        (-336.115, 0.1, None),
        (36.95, 4.513, 1.618),
        (260.776, d5, None),  # 5
        (150.57, 0.7, 1.883),
        (7.972, 4.442, None),
        (-16.831, 0.7, 1.85135),
        (24.193, 0.08, None),
        (28.201, 2.001, 1.94595),  # 10
        (-32.321, d11, None),
        (0.0, 1.33, None),
        (7.942, 3.37, 1.72903),
        (-65.147, 0.1, None),
        (31.845, 1.002, 1.85026),  # 15
        (7.744, 0.809, None),
        (12.361, 1.377, 2.00069),
        (5.751, 1.615, 1.64769),
        (140.689, d19, None),
        (15.94, 1.997, 1.56883),  # 20
        (-60.13, 0.8, 1.91082),
        (68.478, d22, None),
        (-57.448, 1.75, 1.53048),
        (-24.091, 0.6, None),
        (0.0, 0.6, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
