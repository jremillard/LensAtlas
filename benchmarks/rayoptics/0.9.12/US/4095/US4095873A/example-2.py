"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (290.595, 41.024, 1.618),  # 1
    (867.896, 0.488, None),
    (146.068, 5.854, 1.64),
    (70.405, 43.805, None),
    (164.917, 5.854, 1.618),  # 5
    (66.983, 24.732, None),
    (0.0, 7.317, 1.51633),
    (0.0, 2.439, None),
    (497.78, 9.756, 1.72),
    (243.902, 70.732, 1.80518),  # 10
    (-557.507, 13.659, None),
    (558.663, 49.854, 1.72916),
    (-146.74, 0.39, None),
    (-369.015, 6.829, 1.84666),
    (194.379, 17.024, None),  # 15
    (-1876.346, 5.81, 1.84666),
    (539.834, 29.512, 1.6968),
    (-166.635, 0.488, None),
    (340.673, 26.439, 1.7725),
    (-375.661, 178.161, None),  # 20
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
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
