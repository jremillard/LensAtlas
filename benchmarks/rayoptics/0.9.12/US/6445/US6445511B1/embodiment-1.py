"""Telephoto lens, 9 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.3836, 0.05418, 1.497),  # 1
    (-5.4818, 0.00095, None),
    (0.2441, 0.06205, 1.497),
    (0.0, 0.00668, None),
    (-8.0289, 0.01397, 1.65412),  # 5
    (0.4817, 0.0009, None),
    (0.1807, 0.02676, 1.834),
    (0.1369, 0.05243, None),
    (1.7567, 0.0243, 1.80518),
    (-1.004, 0.02013, 1.757),  # 10
    (0.3185, 0.10813, None),
    (0.0, 0.02918, None),
    (-0.3967, 0.08341, 1.74),
    (-0.697, 0.06825, None),
    (0.8508, 0.0296, 1.8061),  # 15
    (0.3382, 0.04807, 1.755),
    (-0.8388, 0.43423, None),  # 17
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
