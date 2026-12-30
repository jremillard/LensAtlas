"""Projection zoom lens, 18 elements, 1.363 to 1 mm, f/2.5 to 2.398. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d12, d14, d21, d33, d41
    1: (0.184, 0.48, 0.071, 0.742, 0.522, 0.959, 0.012),
    2: (0.184, 0.72, 0.183, 0.39, 0.946, 0.536, 0.012),
    3: (0.184, 1.045, 0.177, 0.071, 1.363, 0.119, 0.012),
}


def rows(d8, d10, d12, d14, d21, d33, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (3.129, 0.355, 1.56883),  # 1
        (0.0, 0.007, None),
        (4.296, 0.123, 1.65844),
        (1.543, 0.448, None),
        (83.309, 0.097, 1.497),  # 5
        (1.908, 0.609, None),
        (-1.582, 0.082, 1.7552),
        (-12.787, d8, None),
        (-5.349, 0.244, 1.51823),
        (-1.585, d10, None),  # 10
        (0.0, 0.19, 1.62004),
        (-4.543, d12, None),
        (2.478, 0.203, 1.744),
        (0.0, d14, None),
        (8.283, 0.063, 1.437),  # 15
        (1.474, 0.265, None),
        (-1.941, 0.056, 1.437),
        (2.935, 0.764, None),
        (5.598, 0.144, 1.744),
        (-4.645, 0.708, None),  # 20
        (0.0, d21, None),
        (-3.656, 0.127, 1.497),
        (-1.456, 0.142, None),
        (-1.276, 0.06, 1.7859),
        (-8.233, 0.083, None),  # 25
        (19.662, 0.159, 1.497),
        (-2.279, 0.071, None),
        (6.903, 0.19, 1.497),
        (-2.441, 0.071, None),
        (-42.002, 0.073, 1.8061),  # 30
        (2.282, 0.164, None),
        (3.388, 0.153, 1.497),
        (-11.557, d33, None),
        (8.909, 0.12, 1.497),
        (-6.836, 0.147, None),  # 35
        (2.525, 0.195, 1.497),
        (0.0, 0.439, None),
        (0.0, 2.767, 1.5168),
        (0.0, 0.119, None),
        (0.0, 0.071, 1.48749),  # 40
        (0.0, d41, None),  # 41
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
