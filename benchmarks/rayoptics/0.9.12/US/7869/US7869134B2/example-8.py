"""Zoom lens, 5 elements, 4.5 to 12.8 mm, f/3.0 to 6.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.23  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (7.87, 1.4, 2.73),
    2: (3.148, 6.57, 1.607),
    3: (1.4, 9.596, 1.002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00119, -6.14e-05, 3.29e-06, -6.94e-08),
    3: (0.0, 0.000327, -0.000111, 1.23e-05, -4.6e-07),
    5: (0.0, -0.000289, -0.000287, 0.000183, -4.89e-05),
    7: (0.0, 0.0122, 0.00127, 0.000615, -5.32e-05),
    8: (0.0, 0.00113, -0.00027, 2.04e-05, 6.32e-08),
    9: (0.0, 0.00508, -0.000217, -5.6e-06, 1.58e-06),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-8.949, 0.8, 1.53048),  # 1
        (5.617, 2.017, 1.5834),
        (21.591, d3, None),
        (0.0, 0.1, None),
        (3.15, 2.192, 1.85),  # 5
        (-6.648, 0.807, 1.84666),
        (3.698, d7, None),
        (-23.875, 1.589, 1.5834),
        (-4.277, d9, None),
        (0.0, 0.5, 1.5168),  # 10
        (0.0, 0.5, None),  # 11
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
