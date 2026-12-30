"""Camera lens, 9 elements, 11.6 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.58  # no value depends on it
DISTANCE = 206.8  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.57, 1.51633),  # 1
    (0.0, 1.8842, None),
    (30.102, 2.6763, 1.64769),
    (0.0, 0.0669, None),
    (28.7451, 1.2043, 1.6968),  # 5
    (9.5362, 13.8229, None),
    (58.2349, 2.0072, 1.755),
    (16.2469, 4.4493, None),
    (0.0, 1.5991, 1.72916),
    (3.5648, 4.0278, 1.60342),  # 10
    (-28.4373, 0.3212, None),
    (0.0, 1.5188, None),
    (-19.2684, 2.6763, 1.7495),
    (-7.895, 1.0437, 1.80518),
    (65.5036, 0.6222, None),  # 15
    (0.0, 1.6392, 1.62041),
    (-11.2156, 0.0669, None),
    (-67.6787, 1.9336, 1.62041),
    (-10.6054, 0.1338, None),
    (0.0, 1.4719, None),  # 20
    (0.0, 5.9079, None),
    (0.0, 9.3669, 1.51663),
    (0.0, 19.9717, None),  # 23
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
