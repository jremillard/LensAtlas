"""Camera lens, 11 elements, 1 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.8191, 0.138164, 1.62299),  # 1
    (1.60408, 0.398024, None),
    (4.87862, 0.332861, 1.6425),
    (-6.62313, 0.336934, None),
    (2.25473, 0.141277, 1.744),  # 5
    (0.79371, 0.543265, None),
    (-1.38496, 0.529119, 1.62004),
    (-2.7243, 0.038339, None),
    (10.56737, 0.178584, 1.6425),
    (-3.64117, 0.264594, None),  # 10
    (1.59675, 0.285969, 1.7847),
    (-56.84085, 0.408633, None),
    (-10.07983, 0.074812, 1.80518),
    (1.33822, 0.204165, None),
    (-9.53618, 0.068505, 1.7847),  # 15
    (1.18245, 0.396121, 1.713),
    (-2.5394, 0.002016, None),
    (2.68615, 0.209613, 1.6425),
    (-4.65915, 0.002016, None),
    (2.33476, 0.184984, 1.56384),  # 20
    (-7.91351, 1.53252, None),  # 21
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
