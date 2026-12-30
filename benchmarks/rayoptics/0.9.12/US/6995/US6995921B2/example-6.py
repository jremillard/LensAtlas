"""Zoom lens, 9 elements, 5.98 to 16.88 mm, f/2.62 to 4.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (18.638, 4.318, 4.528, 1.000648),
    2: (7.515, 8.821, 5.079, 1.00032),
    3: (1.879, 19.281, 3.094, 1.000498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000319923, -7.49996e-06, 3.11483e-07, -1.90421e-08, 3.91258e-10, -2.01103e-12, -5.49008e-14, 3.1987e-16),
    9: (0.0, -9.62105e-05, -9.78873e-07, 1.62625e-08, -8.46903e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000162639, 2.90705e-05, -3.68616e-06, 2.00067e-07, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -1.57048e-05, 5.24326e-06, -2.3962e-07, 4.62003e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (39.911, 1.2, 1.7725),  # 1
        (9.332, 1.43, None),
        (14.88, 1.4, 1.8061),
        (7.003, 3.5, None),
        (14.03, 3.37, 1.72825),  # 5
        (-46.632, 1.0, 1.834),
        (77.937, d7, None),
        (0.0, 1.0, None),
        (9.009, 1.92, 1.7725),
        (51.825, 1.69, None),  # 10
        (11.244, 1.05, 1.84666),
        (5.0, 2.68, 1.63854),
        (6.754, 0.46, None),
        (17.306, 1.56, 1.48749),
        (-40.559, d15, None),  # 15
        (22.283, 1.85, 1.58913),
        (-426.355, d17, None),
        (0.0, 1.43, 1.5168),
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
