"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.7125, 0.1509, 1.58913),  # 1
    (7.2659, 0.007, None),
    (1.4893, 0.0526, 1.54869),
    (0.4495, 0.1937, None),
    (0.8255, 0.0842, 1.8061),  # 5
    (1.6042, 0.0681, None),
    (4.2025, 0.0351, 1.59551),
    (0.5165, 0.1084, None),
    (1.9171, 0.1158, 1.80518),
    (-1.867, 0.3538, 1.54869),  # 10
    (0.0, 0.0772, None),
    (2.6999, 0.1719, 1.7725),
    (-0.7704, 0.0616, None),
    (-0.9343, 0.0351, 1.80518),
    (1.5313, 0.0766, None),  # 15
    (-1.6006, 0.0807, 1.6968),
    (-0.8102, 0.0053, None),
    (8.2287, 0.1193, 1.6968),
    (-1.1918, 1.287998, None),  # 19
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
