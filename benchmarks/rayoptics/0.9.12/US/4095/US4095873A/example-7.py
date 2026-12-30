"""Camera lens, 9 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (408.859, 35.151, 1.618),  # 1
    (1326.694, 0.485, None),
    (142.718, 5.828, 1.618),
    (78.421, 32.426, None),
    (128.29, 5.865, 1.618),  # 5
    (81.441, 18.98, None),
    (161.794, 5.842, 1.618),
    (78.193, 22.788, None),
    (0.0, 7.282, 1.51633),
    (0.0, 0.485, None),  # 10
    (325.243, 88.18, 1.80518),
    (-381.074, 13.592, None),
    (807.84, 60.41, 1.72916),
    (-156.014, 0.388, None),
    (-497.315, 7.661, 1.92286),  # 15
    (194.265, 15.638, None),
    (-4152.361, 34.213, 1.72916),
    (-187.957, 0.485, None),
    (336.916, 22.55, 1.72916),
    (-403.796, 179.427, None),  # 20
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
