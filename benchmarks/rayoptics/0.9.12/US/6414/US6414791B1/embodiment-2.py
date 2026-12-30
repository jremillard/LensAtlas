"""Zoom lens, 13 elements, 7.7 to 21.83 mm, f/2 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d14, d25, d33
    1: (39.53, 1.49, 1.06, 2.026647),
    2: (19.03, 12.68, 10.38, 2.031178),
    3: (3.57, 7.61, 30.91, 2.062122),
}


def rows(d8, d14, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (-77.776, 1.83, 1.80518),  # 1
        (-25.186, 0.15, None),
        (-72.09, 0.6, 1.883),
        (10.635, 20.02, None),
        (0.0, 6.53, None),  # 5
        (-17.316, 2.28, 1.834),
        (-12.117, 0.8, 1.48749),
        (-29.752, d8, None),
        (-16.89, 1.4, 1.60342),
        (-19.588, 0.15, None),  # 10
        (-225.635, 3.62, 1.497),
        (-40.744, 0.16, None),
        (143.29, 3.53, 1.497),
        (-93.501, d14, None),
        (20.469, 9.6, 1.497),  # 15
        (-118.264, 0.38, None),
        (79.804, 3.25, 1.48749),
        (-187.608, 0.95, None),
        (-65.602, 1.3, 1.7725),
        (90.168, 1.21, None),  # 20
        (63.318, 1.2, 1.834),
        (11.129, 9.2, 1.60311),
        (-21.899, 0.4, None),
        (-18.428, 1.0, 1.7859),
        (-71.127, d25, None),  # 25
        (0.0, 1.6, 1.51633),
        (0.0, 4.0, None),
        (0.0, 0.81, 1.55),
        (0.0, 1.6, 1.52),
        (0.0, 20.0, 1.58913),  # 30
        (0.0, 0.57, 1.55),
        (0.0, 0.8, 1.51633),
        (0.0, d33, None),  # 33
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
