"""Zoom lens, 4 elements, 25.57 to 49.22 mm, f/8 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (12.69, 7.27),
    2: (5.05, 36.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 3.7184e-05, 1.2695e-06, -1.813e-08, -3.8821e-11, 1.3043e-12, 8.2291e-15),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-10.69, 2.46, 1.813),  # 1
        (-14.49, 1.0, None),
        (17.82, 7.68, 1.489),
        (-13.06, d4, None),
        (-6.93, 1.5, 1.493),  # 5
        (-8.11, 0.1, None),
        (-17.67, 0.5, 1.697),
        (-203.84, d8, None),  # 8
    ]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = table[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)], first=1))
radius, thickness, index = table[2]
out["element_2"] = focal_length(build([(radius, thickness, index), (table[3][0], 0.0, None)], first=3))
radius, thickness, index = table[4]
out["element_3"] = focal_length(build([(radius, thickness, index), (table[5][0], 0.0, None)], first=5))
radius, thickness, index = table[6]
out["element_4"] = focal_length(build([(radius, thickness, index), (table[7][0], 0.0, None)], first=7))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
