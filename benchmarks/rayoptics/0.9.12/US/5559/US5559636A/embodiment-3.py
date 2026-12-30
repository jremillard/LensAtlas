"""Zoom lens, 11 elements, 36.05 to 68 mm, f/2.8 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d21
    1: (3.5, 11.6, 8.458232),
    2: (6.65, 7.06, 19.27458),
    3: (10.17, 3.74, 32.259241),
}


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-60.0, 1.5, 1.834),  # 1
        (109.368, 0.42, None),
        (82.723, 4.8, 1.58913),
        (-43.06, 0.1, None),
        (45.527, 2.78, 1.58913),  # 5
        (648.48, d6, None),
        (-23.356, 1.2, 1.83481),
        (45.23, 3.0, 1.80518),
        (-54.641, 6.05, None),
        (0.0, 1.0, None),  # 10
        (52.301, 6.7, 1.51633),
        (-13.035, 1.5, 1.80518),
        (-23.973, 0.1, None),
        (91.465, 3.0, 1.58913),
        (-40.623, d15, None),  # 15
        (-87.414, 3.8, 1.80518),
        (-24.533, 1.86, None),
        (-23.7, 1.3, 1.834),
        (-100.63, 4.31, None),
        (-17.903, 1.4, 1.7725),  # 20
        (-711.363, d21, None),  # 21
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
