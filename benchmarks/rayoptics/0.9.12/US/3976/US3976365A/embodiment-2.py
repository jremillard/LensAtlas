"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.2985, 0.1861, 1.72),  # 1
    (6.1755, 0.006, None),
    (1.2449, 0.0698, 1.72),
    (0.5505, 0.2117, None),
    (2.718, 0.0698, 1.757),  # 5
    (0.6417, 0.0921, None),
    (3.1449, 0.5624, 1.61659),
    (-6.8093, 0.0047, None),
    (1.1094, 0.0698, 1.67),
    (0.6664, 0.3582, 1.5927),  # 10
    (-2.2077, 0.0791, None),
    (-19.9488, 0.2256, 1.762),
    (-0.8204, 0.0698, 1.80518),
    (1.5855, 0.1037, None),
    (-4.4064, 0.1303, 1.618),  # 15
    (-0.9207, 0.007, None),
    (7.4043, 0.1396, 1.6968),
    (-1.8352, 1.744904, None),  # 18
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
