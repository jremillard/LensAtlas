"""Zoom lens, 12 elements, 32.5 to 43.976 mm, f/3 to 2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d11, d14, d19, d27
    1: (3.99, 0.7, 11.3, 5.5, 9.2, 0.52),
    2: (6.053, 2.747, 7.19, 9.61, 5.09, 0.52),
    3: (9.148, 4.128, 2.714, 14.086, 0.614, 0.52),
}


def rows(d6, d9, d11, d14, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (157.44, 4.7, 1.62041),  # 1
        (-157.44, 0.2, None),
        (98.548, 2.0, 1.62041),
        (27.738, 15.3, None),
        (-27.075, 1.6, 1.5168),  # 5
        (132.895, d6, None),
        (0.0, 6.0, 1.7725),
        (-25.51, 1.6, 1.7552),
        (-45.607, d9, None),
        (44.493, 4.6, 1.7725),  # 10
        (-161.152, d11, None),
        (0.0, 9.2, None),
        (-40.663, 1.5, 1.48749),
        (40.663, d14, None),
        (323.724, 4.5, 1.618),  # 15
        (-52.163, 1.6, 1.80518),
        (96.651, 3.0, None),
        (0.0, 7.0, 1.4931),
        (-34.312, d19, None),
        (103.351, 5.3, 1.5168),  # 20
        (-103.351, 0.3, None),
        (46.574, 4.5, 1.58913),
        (206.718, 11.16, None),
        (0.0, 25.0, 1.5168),
        (0.0, 5.0, None),  # 25
        (0.0, 3.0, 1.50847),
        (0.0, d27, None),  # 27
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
