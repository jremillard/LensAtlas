"""Endoscope objective with two field angles, switched by a relay lens. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.041  # no value depends on it

POSITIONS = {  # object distance, d12, d18
    1: (10.0, 4.0, 3.4),
    2: (10.0, 3.4, 4.0),
    3: (20.11, 4.4, 3.1),
    4: (5.37, 3.4, 4.1),
}


def rows(d12, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.8155),  # 1
        (0.7018, 0.25, None),
        (11.5555, 0.95, 1.72342),
        (0.0, 0.05, None),
        (0.0, 0.05, None),  # 5
        (-6.1735, 1.0, 1.72),
        (-1.1219, 0.1, None),
        (4.1339, 1.3, 1.72),
        (-0.953, 0.4, 1.78472),
        (-5.7925, 1.8, None),  # 10
        (4.4328, 0.5, 1.62041),
        (-3.1553, d12, None),
        (1.8283, 0.5, 1.62041),
        (-0.9837, 0.2, 1.7995),
        (-8.6943, 0.4, None),  # 15
        (8.6943, 0.2, 1.7995),
        (0.9837, 0.5, 1.62041),
        (-1.8283, d18, None),
        (-2.2654, 0.5, 1.62004),
        (0.0, 0.0, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
