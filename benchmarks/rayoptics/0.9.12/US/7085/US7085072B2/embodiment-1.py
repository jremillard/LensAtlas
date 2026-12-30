"""Zoom lens, 5 elements, 3.333 to 5.8903 mm, f/2.7957 to 3.7268. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d10, d14
    1: (0.85, 6.75574, 3.97303, 0.5),
    2: (3.43876, 2.84989, 5.29013, 0.5),
    3: (3.85723, 0.85, 6.87154, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.001329, -2.0689e-05, 7.1586e-07, -1.1383e-08),
    4: (0.0, -0.0039348, 2.9702e-05, 8.1543e-06, 0.0),
    6: (0.0, -0.0020495, 0.00015796, 8.5496e-06, 0.0),
    8: (0.0, -0.0011833, -4.8921e-06, -1.2371e-06, 0.0),
    10: (0.0, 0.0053926, 0.00021493, 0.00011778, 0.0),
}  # fmt: skip


def rows(d3, d6, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-7.67, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, d3, None),
        (-56.78, 0.7, 1.5673),
        (3.37, 1.44, 1.7552),  # 5
        (8.78, d6, None),
        (0.0, 0.0, None),
        (3.45, 4.2, 1.6204),
        (-3.17, 0.7, 1.7552),
        (-22.46, d10, None),  # 10
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),
        (0.0, d14, None),  # 14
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
