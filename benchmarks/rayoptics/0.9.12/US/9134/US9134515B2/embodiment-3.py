"""Telephoto lens, 14 elements, 180 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d17, d18, d23
    1: (1e10, 4.6, 29.87, 20.17, 26.46),
    2: (439.78, 19.25, 15.22, 10.69, 35.94),
    3: (266.78, 32.14, 2.33, 1.5, 45.13),
}


def rows(d12, d17, d18, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (111.997, 9.43, 1.48749),  # 1
        (-73.568, 2.52, None),
        (-67.743, 1.99, 1.8),
        (241.712, 2.75, None),
        (334.45, 4.54, 1.80518),  # 5
        (-164.182, 0.5, None),
        (58.789, 8.26, 1.497),
        (-371.103, 0.79, None),
        (66.071, 1.99, 1.804),
        (31.478, 1.05, None),  # 10
        (32.198, 8.68, 1.48749),
        (169.268, d12, None),
        (-265.243, 1.6, 1.72916),
        (54.68, 4.3, None),
        (-159.871, 1.6, 1.62041),  # 15
        (47.041, 4.78, 1.80518),
        (505.044, d17, None),
        (0.0, d18, None),
        (46.61, 6.11, 1.713),
        (-221.183, 0.29, None),  # 20
        (44.068, 7.79, 1.497),
        (-47.056, 2.0, 1.56732),
        (24.271, d23, None),
        (-33.708, 2.5, 1.7725),
        (-186.055, 5.0, None),  # 25
        (178.323, 5.67, 1.63854),
        (-57.586, 59.77, None),  # 27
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
