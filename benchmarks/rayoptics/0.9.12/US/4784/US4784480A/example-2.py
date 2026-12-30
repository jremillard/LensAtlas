"""Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.58828, 0.08629, 1.8061),  # 1
    (1.42115, 0.0025, None),
    (0.30421, 0.10346, 1.60311),
    (0.854, 0.00065, None),
    (0.84111, 0.02, 1.68893),  # 5
    (0.2286, 0.27228, None),
    (-0.32874, 0.0225, 1.6727),
    (-6.92733, 0.07435, 1.8061),
    (-0.53667, 0.0025, None),
    (-25.61956, 0.09827, 1.7725),  # 10
    (-0.6383, 0.5780769, None),  # 11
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
out["f_a"] = None  # this program cannot calculate it
out["f_b"] = None  # this program cannot calculate it
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
