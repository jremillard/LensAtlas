"""Camera lens, 9 elements, 1.008 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.38248, 0.05, 1.6968),  # 1
    (0.697671, 0.29, None),
    (8.82301, 0.13, 1.51823),
    (-4.05416, 0.01, None),
    (1.25431, 0.04, 1.6425),  # 5
    (0.504859, 0.23, None),
    (-21.73913, 0.05, 1.70154),
    (0.9285, 0.15, 1.69895),
    (-3.7037, 0.01, None),
    (1.15308, 0.5, 1.6968),  # 10
    (-0.94805, 0.134, None),
    (-0.84184, 0.15, 1.76182),
    (1.46366, 0.0625, None),
    (-1.58479, 0.0963, 1.62041),
    (-0.71378, 0.01, None),  # 15
    (100.0, 0.1, 1.62041),
    (-0.93275, 1.541, None),  # 17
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
