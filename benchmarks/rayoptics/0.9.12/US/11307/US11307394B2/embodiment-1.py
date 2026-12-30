"""Telephoto lens, 15 elements, 584.99 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d17, d22
    1: (1e10, 42.45, 2.0, 87.86),
    2: (704.64, 14.73, 97.75, 19.83),
}


def rows(d14, d17, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (295.87, 15.32, 1.53172),  # 1
        (-820.777, 80.0, None),
        (162.65, 18.67, 1.43387),
        (-267.983, 0.3, None),
        (-274.338, 4.45, 1.738),  # 5
        (265.772, 15.34, None),
        (101.909, 14.7, 1.43387),
        (502.413, 1.0, None),
        (70.098, 5.3, 1.6134),
        (64.206, 47.22, None),  # 10
        (117.719, 7.15, 1.89286),
        (-1287.475, 2.4, 1.90366),
        (66.627, 7.54, None),
        (0.0, d14, None),
        (81.657, 1.9, 1.85478),  # 15
        (64.825, 7.48, 1.72916),
        (459.45, d17, None),
        (99.099, 4.26, 1.74077),
        (-252.439, 1.62, 1.83481),
        (71.825, 2.04, None),  # 20
        (1875.835, 1.57, 1.72916),
        (71.309, d22, None),
        (503.096, 2.0, 1.8081),
        (105.318, 5.17, None),
        (111.733, 8.06, 1.738),  # 25
        (-104.506, 2.5, 1.92286),
        (-128.715, 87.97, None),  # 27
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
