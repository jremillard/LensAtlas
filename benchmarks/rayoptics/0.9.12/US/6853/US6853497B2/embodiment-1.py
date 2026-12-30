"""Wide-angle zoom lens for a reflex camera, 11 elements, 18.5 to 33.99 mm, f/4.2 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.92  # no value depends on it

POSITIONS = {  # d8, d11, d21
    1: (14.5, 7.24, 37.0),
    2: (7.74, 4.31, 44.61),
    3: (1.4, 1.4, 58.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -2.2215e-06, 1.4363e-07, -7.2523e-10),
    6: (-1.0, -4.8036e-05, 4.3888e-08, -9.1037e-10),
}  # fmt: skip


def rows(d8, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (34.174, 1.5, 1.7725),  # 1
        (14.648, 8.49, None),
        (57.681, 1.5, 1.7725),
        (18.098, 4.76, None),
        (64.183, 2.6, 1.52538),  # 5
        (27.812, 1.9, None),
        (83.922, 3.63, 1.80518),
        (-87.099, d8, None),
        (24.334, 4.33, 1.53172),
        (-18.211, 1.6, 1.834),  # 10
        (-131.698, d11, None),
        (0.0, 1.7, None),
        (45.117, 2.77, 1.54814),
        (-31.049, 0.15, None),
        (31.703, 3.66, 1.51742),  # 15
        (-18.187, 1.5, 1.79952),
        (177.316, 5.73, None),
        (79.749, 2.0, 1.84666),
        (20.911, 1.42, None),
        (-384.068, 2.64, 1.6968),  # 20
        (-25.001, d21, None),  # 21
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
