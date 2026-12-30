"""Projection lens, 9 elements, 57 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (215.573, 7.4, 1.8052),  # 1
    (60.054, 19.873, None),
    (-86.116, 6.198, 1.7292),
    (214.588, 5.812, None),
    (-159.767, 25.0, 1.7174),  # 5
    (-97.046, 1.422, None),
    (233.759, 19.0, 1.7292),
    (-110.662, 133.385, None),
    (0.0, 34.694, None),
    (119.584, 11.3, 1.8061),  # 10
    (52.245, 3.364, None),
    (192.641, 7.5, 1.5168),
    (-65.831, 12.288, None),
    (-37.013, 5.0, 1.5827),
    (293.564, 15.6, 1.497),  # 15
    (-48.182, 0.2, None),
    (181.597, 15.0, 1.497),
    (-65.785, 17.0, None),
    (0.0, 116.5, 1.5168),
    (0.0, 3.0, 1.5085),  # 20
    (0.0, 0.3770602, None),  # 21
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
