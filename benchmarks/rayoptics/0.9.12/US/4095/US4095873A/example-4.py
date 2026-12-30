"""Camera lens, 11 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (427.02, 34.858, 1.618),  # 1
    (1503.451, 0.485, None),
    (139.474, 7.069, 1.62041),
    (77.004, 29.367, None),
    (129.595, 5.908, 1.618),  # 5
    (81.507, 15.705, None),
    (148.761, 5.37, 1.62041),
    (75.801, 23.062, None),
    (0.0, 7.282, 1.51633),
    (0.0, 1.876, None),  # 10
    (357.74, 10.712, 1.6935),
    (382.976, 79.048, 1.80518),
    (-713.896, 13.592, None),
    (628.8, 56.899, 1.72),
    (-160.17, 0.388, None),  # 15
    (-723.035, 5.819, 1.84666),
    (189.463, 16.275, None),
    (1358.156, 47.573, 1.757),
    (-197.235, 0.485, None),
    (285.591, 5.81, 1.84666),  # 20
    (180.289, 33.113, 1.618),
    (-450.043, 178.65, None),  # 22
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:8]))
print(json.dumps(out))
