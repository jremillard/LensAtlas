"""Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.5564, 0.09565, 1.8061),  # 1
    (1.40537, 0.00241, None),
    (0.30764, 0.09779, 1.65844),
    (0.72123, 0.00376, None),
    (0.78664, 0.0241, 1.76182),  # 5
    (0.22933, 0.24161, None),
    (-0.33772, 0.04034, 1.68893),
    (-0.42778, 0.00241, None),
    (-3.18394, 0.0241, 1.56732),
    (0.831, 0.11878, 1.7432),  # 10
    (-0.65939, 0.5410168, None),  # 11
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
out["f_a"] = None  # this program cannot calculate it
out["f_b"] = None  # this program cannot calculate it
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
