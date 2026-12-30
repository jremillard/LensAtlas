"""Wide-angle lens, 11 elements, 18.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d8, d14
    1: (1e10, 14.478, 2.601),
    2: (163.31, 15.42, 1.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.0, 3.758e-05, -3.151e-08, -2.401e-10, -6.69e-12),
    21: (0.0, 3.102e-05, 1.164e-07, 1.161e-10, 0.0),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (32.358, 1.3, 1.7725),  # 1
        (16.575, 2.498, None),
        (20.292, 1.2, 1.7725),
        (15.398, 5.277, None),
        (29.47, 2.384, 1.68667),  # 5
        (43.823, 0.2, None),
        (25.523, 1.3, 1.8),
        (10.5, d8, None),
        (39.795, 4.2, 1.62664),
        (-23.221, 0.275, None),  # 10
        (-22.338, 1.5, 1.804),
        (285.421, 0.2, None),
        (28.612, 5.0, 1.5374),
        (-32.06, d14, None),
        (45.079, 6.994, 1.48749),  # 15
        (-17.17, 1.4, 1.84666),
        (-42.431, 6.498, None),
        (-282.43, 1.3, 1.834),
        (20.078, 0.105, None),
        (21.156, 4.137, 1.58636),  # 20
        (-27.341, 36.397977, None),  # 21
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
