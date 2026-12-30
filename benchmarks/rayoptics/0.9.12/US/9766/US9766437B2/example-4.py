"""Endoscope objective, 7 elements, f/3.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.04  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (22.0, 0.32602, 2.77813),
    2: (3.3, 2.52093, 0.58323),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.44, 1.88815),  # 1
        (1.4956, 0.6649, None),
        (0.0, 0.715, 1.51965),
        (0.0, 0.229, None),
        (-5.8091, 0.4486, 1.88815),  # 5
        (2.1545, 1.6075, 1.85504),
        (-9.0988, d7, None),
        (2.0446, 0.5475, 1.70442),
        (2.0342, d9, None),
        (0.0, 0.1028, None),  # 10
        (4.7908, 1.5177, 1.59667),
        (-1.3254, 0.33, 1.97189),
        (-3.0836, 0.0722, None),
        (32.9197, 0.5799, 1.70442),
        (-3.4904, 0.6655, None),  # 15
        (0.0, 3.9225, 1.73234),
        (0.0, 0.88, None),  # 17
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
print(json.dumps(out))
