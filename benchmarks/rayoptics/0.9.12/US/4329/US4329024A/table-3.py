"""Night vision lens, 10 elements, 100 mm, f/1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (188.652, 6.31, 1.56384),  # 1
    (645.671, 0.311, None),
    (127.144, 16.441, 1.56384),
    (-184.426, 3.553, 1.6727),
    (390.435, 0.311, None),  # 5
    (94.296, 14.043, 1.53996),
    (-269.735, 3.553, 1.55115),
    (110.783, 89.452, None),
    (31.68, 6.155, 1.56384),
    (-81.804, 2.211, 1.69895),  # 10
    (-198.95, 0.76, None),
    (0.0, 1.141, None),
    (0.0, 1.863, 1.54739),
    (0.0, 19.404, 1.69895),
    (0.0, 1.261, None),  # 15
    (-63.735, 1.894, 1.69895),
    (58.073, 4.963, None),  # 17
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
