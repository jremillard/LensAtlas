"""Wide-angle lens, 14 elements, 18.4 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d21, d26
    1: (1e10, 3.25, 40.048825),
    2: (532.34, 2.61, 40.678825),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9329, 7.1246e-06, 1.5023e-08, -5.7385e-11, 0.0),
    4: (1.0611, 5.9249e-06, 1.1348e-08, 8.2102e-11, 0.0),
    24: (0.0, -6.7821e-06, -7.6951e-09, 3.1216e-11, -7.677e-14),
}  # fmt: skip


def rows(d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (46.689, 2.5, 1.6779),  # 1
        (15.662, 12.59, None),
        (49.621, 2.0, 1.741),
        (24.385, 10.01, None),
        (-52.182, 2.0, 1.49782),  # 5
        (48.151, 3.96, None),
        (42.796, 7.47, 1.8044),
        (-70.815, 0.8, None),
        (29.872, 3.0, 1.83481),
        (22.318, 4.17, None),  # 10
        (38.373, 1.0, 1.62374),
        (18.57, 10.45, 1.5168),
        (-44.148, 0.1, None),
        (0.0, 5.0, None),
        (-51.745, 1.0, 1.83481),  # 15
        (81.989, 0.1, None),
        (38.285, 4.9, 1.57099),
        (-193.104, 0.11, None),
        (-249.218, 1.0, 1.77279),
        (41.277, 8.31, 1.49782),  # 20
        (-37.82, d21, None),
        (46.769, 7.54, 1.49782),
        (-42.145, 0.1, None),
        (-602.68, 1.0, 1.8061),
        (23.141, 7.63, 1.58913),  # 25
        (-97.706, d26, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
