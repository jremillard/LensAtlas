"""Camera lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.64962, 0.06, 1.6228),  # 1
    (0.71623, 0.28, None),
    (14.81481, 0.13, 1.51823),
    (-3.4188, 0.01, None),
    (1.20831, 0.04, 1.62299),  # 5
    (0.49574, 0.23, None),
    (0.0, 0.05, 1.68273),
    (0.97761, 0.15, 1.69895),
    (-3.77074, 0.01, None),
    (1.16782, 0.5, 1.64),  # 10
    (-0.88292, 0.134, None),
    (-0.82802, 0.15, 1.76182),
    (1.50082, 0.0625, None),
    (-1.67112, 0.0963, 1.62041),
    (-0.73078, 0.01, None),  # 15
    (100.0, 0.1, 1.6223),
    (-0.90074, 1.5267, None),  # 17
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
