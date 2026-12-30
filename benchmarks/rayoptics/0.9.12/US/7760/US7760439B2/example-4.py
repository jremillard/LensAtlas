"""Zoom lens, 6 elements, 4.6 to 13 mm, f/3 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (9.141, 2.58, 0.624),
    2: (3.905, 0.711, 7.729),
    3: (1.5, 5.287, 5.558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00254, -0.000171, 5.43e-06, -5.04e-08),
    2: (0.0, -0.00214, 0.000464, -3.81e-05, -5.43e-07),
    3: (0.0, -0.00359, 0.000361, -1.06e-05, -6.74e-07),
    4: (0.0, -0.00288, 0.000218, -7.21e-06, -6.53e-07),
    6: (0.0, -0.000832, -9.94e-06, -2.17e-05, 2.15e-07),
    7: (0.0, 0.00449, -0.00135, 0.000338, -3.55e-05),
    8: (0.0, 0.00136, -0.00198, 0.000665, -8.78e-05),
    9: (0.0, 0.00654, -1.89e-05, 0.000538, -4.78e-05),
    10: (0.0, 0.000219, 0.000383, -1.72e-05, -2.7e-06),
    11: (0.0, 0.000428, 0.000385, 9.31e-08, -4.19e-06),
    12: (0.0, 0.00103, -0.000223, 3.52e-05, -1.13e-06),
    13: (0.0, 0.00256, -0.000525, 5.83e-05, -1.44e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-19.573, 0.7, 1.53048),  # 1
        (3.571, 1.41, None),
        (5.935, 1.507, 1.7985),
        (10.024, d4, None),
        (0.0, 0.1, None),  # 5
        (3.177, 2.319, 1.58913),
        (-7.159, 0.145, None),
        (-20.246, 0.7, 1.72009),
        (5.554, d9, None),
        (20.738, 0.7, 1.53048),  # 10
        (10.113, d11, None),
        (20.533, 2.126, 1.5834),
        (-14.849, 2.038, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.54, None),  # 15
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
