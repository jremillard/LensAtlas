"""Wide-angle lens, 12 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (159.297, 18.628, 1.6172),  # 1
    (403.963, 0.49, None),
    (128.712, 4.412, 1.7847),
    (52.053, 16.667, None),
    (98.213, 4.412, 1.6968),  # 5
    (50.694, 17.158, None),
    (539.236, 14.706, 1.77279),
    (50.492, 28.923, 1.62588),
    (-78.434, 4.902, 1.59319),
    (-612.769, 0.98, None),  # 10
    (156.869, 16.177, 1.64831),
    (-689.6, 7.353, None),
    (-489.629, 16.177, 1.61266),
    (-79.234, 15.197, None),
    (-102.945, 22.06, 1.77279),  # 15
    (-69.611, 5.392, 1.78472),
    (230.401, 4.412, None),
    (-445.107, 10.295, 1.60311),
    (-82.241, 0.49, None),
    (784.344, 13.726, 1.59319),  # 20
    (-134.003, 188.464184, None),  # 21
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
