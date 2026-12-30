"""Endoscope objective, 6 elements, 1.702 to 1.728 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.085  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (70.0, 0.4698, 0.3495),
    2: (40.0, 0.39946, 0.41984),
    3: (28.0, 0.32941, 0.48989),
}

ASPHERES = {  # surface: K, A4, A6
    3: (3.8508, 0.0157, -0.016576),
    4: (-0.3652, 0.0592, 0.113),
    11: (-0.9439, -0.0204, 0.0),
}  # fmt: skip


def rows(d2, d11):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.77067),  # 1
        (0.0, d2, None),
        (3.274, 0.4, 1.59143),
        (0.7051, 0.4631, None),
        (2.0148, 0.514, 1.92336),  # 5
        (2.8558, 0.0748, None),
        (0.0, 0.0, None),
        (0.0, 0.4, 1.51825),
        (0.0, 0.0357, None),
        (0.0, 1.3335, 1.68084),  # 10
        (-1.4438, d11, None),
        (0.0, 0.9315, 1.71615),
        (-2.0626, 0.35, 1.93429),
        (-5.6045, 0.5121, None),
        (5.7205, 0.8552, 1.59143),  # 15
        (0.0, 0.03, None),
        (0.0, 0.4, 1.51825),
        (0.0, 0.6627, None),
        (0.0, 0.4, 1.51825),
        (0.0, 0.02, 1.5119),  # 20
        (0.0, 0.4, 1.61349),  # 21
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
