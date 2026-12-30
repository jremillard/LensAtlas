"""Wide-angle lens, 10 elements, 1 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (8.9056, 0.6893, 1.90366),  # 1
    (3.4423, 1.3317, None),
    (9.3427, 0.2919, 1.85026),
    (2.3768, 1.6216, None),
    (-6.2363, 0.2957, 1.618),  # 5
    (4.0503, 0.8208, None),
    (13.8774, 1.4308, 1.80518),
    (-8.4386, 0.0358, None),
    (6.9843, 1.0685, 1.8061),
    (-6.9843, 0.6997, None),  # 10
    (-6.2712, 0.3884, 1.6968),
    (257.549, 0.9061, None),
    (0.0, 0.0358, None),
    (9.909, 1.1139, 1.437),
    (-1.1923, 0.5365, 1.84666),  # 15
    (-1.8865, 0.0715, None),
    (3.9985, 1.0109, 1.84666),
    (1.6858, 1.0731, 1.618),
    (-26.1123, 0.1788, None),
    (0.0, 0.5365, 1.5168),  # 20
    (0.0, 1.613, None),  # 21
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[18:-1])
print(json.dumps(out))
