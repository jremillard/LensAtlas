"""Zoom lens, 9 elements, 20.62 to 48.53 mm, f/3.56 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (1e10, 17.539, 3.738, 4.486, 18.952),
    2: (1e10, 7.58, 4.968, 3.256, 27.625),
    3: (1e10, 1.303, 6.574, 1.65, 40.51),
    4: (190.0, 20.49, 3.738, 4.486, 18.952),
    5: (190.0, 10.531, 4.968, 3.256, 27.625),
    6: (190.0, 4.254, 6.574, 1.65, 40.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.83826e-05, 1.99127e-07, 1.60199e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (46.076, 1.2, 1.7433),  # 1
        (13.263, 5.93, None),
        (-52.606, 1.2, 1.65844),
        (106.375, 0.2, None),
        (28.455, 2.37, 1.92286),  # 5
        (64.855, d6, None),
        (21.217, 2.99, 1.48749),
        (-35.555, 0.67, None),
        (0.0, 0.51, None),
        (15.964, 3.72, 1.63854),  # 10
        (-113.115, 0.8, 1.84666),
        (26.449, d12, None),
        (-24.295, 1.5, 1.497),
        (114.966, d14, None),
        (27.87, 3.5, 1.51424),  # 15
        (-26.661, 2.27, None),
        (-24.781, 1.1, 1.5168),
        (-183.0, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 20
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
