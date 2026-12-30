"""Zoom lens, 14 elements, 11.74 to 89.24 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.59  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (0.87605, 41.97115, 4.95439, 20.321838),
    2: (39.83746, 3.25583, 4.70829, 20.321834),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (87.483, 1.3, 1.80518),  # 1
        (47.0, 10.3, 1.6516),
        (-401.884, 0.1, None),
        (49.6, 5.4, 1.5168),
        (128.7841, d5, None),  # 5
        (89.827, 1.0, 1.713),
        (15.4, 5.81978, None),
        (-20.4, 1.0, 1.58913),
        (18.0, 3.9, 1.71736),
        (-298.22686, d10, None),  # 10
        (-23.854, 1.0, 1.60311),
        (-224.93405, d12, None),
        (-156.355, 3.8, 1.713),
        (-28.388, 0.1, None),
        (76.101, 7.3, 1.56384),  # 15
        (-22.37, 1.0, 1.75692),
        (-70.437, 0.1, None),
        (30.527, 3.3, 1.713),
        (91.61446, 20.45445, None),
        (80.913, 1.2, 1.80518),  # 20
        (18.378, 4.2, None),
        (29.728, 3.5, 1.51454),
        (-98.097, 0.1, None),
        (30.184, 3.5, 1.51835),
        (-87.0965, d25, None),  # 25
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
print(json.dumps(out))
