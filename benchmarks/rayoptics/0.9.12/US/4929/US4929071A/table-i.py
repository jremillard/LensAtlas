"""Telephoto lens, 10 elements, 1000 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1927.867, 93.759, 1.4565),  # 1
    (-1648.146, 283.367, None),
    (2595.537, 87.508, 1.4565),
    (-846.041, 2.937, None),
    (-818.691, 37.504, 1.6968),  # 5
    (-8142.226, 25.522, None),
    (-1209.561, 37.504, 1.6968),
    (8985.894, 13.345, None),
    (811.63, 87.508, 1.4565),
    (-2010.034, 616.91, None),  # 10
    (0.0, 261.426, None),
    (286.573, 50.005, 1.4565),
    (-513.71, 15.006, None),
    (-324.409, 25.002, 1.6968),
    (-706.264, 19.622, None),  # 15
    (3455.771, 25.002, 1.6968),
    (603.169, 12.772, None),
    (386.595, 50.005, 1.4565),
    (-303.879, 71.919, None),
    (-243.729, 25.002, 1.6968),  # 20
    (388.414, 13.633, None),  # 21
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
