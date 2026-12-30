"""Telephoto lens, 11 elements, 400 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d22
    1: (1e10, 102.683, 25.175, 113.884459),
    2: (3643.49415, 122.483, 5.375, 113.51657),
}


def rows(d8, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (404.62, 12.4, 1.49782),  # 1
        (-739.128, 0.5, None),
        (229.061, 19.0, 1.49782),
        (-576.364, 6.5, None),
        (-504.589, 5.7, 1.7495),  # 5
        (450.293, 1.6, None),
        (174.251, 14.3, 1.49782),
        (610.132, d8, None),
        (774.302, 7.5, 1.79504),
        (-170.747, 3.4, 1.51454),  # 10
        (112.007, 11.2, None),
        (-135.143, 4.5, 1.4645),
        (98.477, d13, None),
        (537.096, 1.5, 1.67163),
        (109.866, 9.7, 1.59319),  # 15
        (-106.723, 26.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, 7.8, None),
        (-180.104, 2.9, 1.79631),
        (-975.725, 1.0, None),  # 20
        (119.226, 5.8, 1.53172),
        (3284.36, d22, None),  # 22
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
out["m_2"] = magnification(lens)
print(json.dumps(out))
