"""Wide-angle camera lens without ghost images, f/2.4, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.091  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (15.066, 1.0, 1.773),  # 1
    (5.203, 3.4, None),
    (0.0, 0.8, 1.618),
    (3.711, 7.9, None),
    (6.193, 1.25, 1.847),  # 5
    (16.321, 0.16, None),
    (0.0, 2.31, None),
    (13.748, 2.3, 1.618),
    (-2.898, 0.5, 1.923),
    (-7.347, 0.1, None),  # 10
    (8.783, 1.75, 1.623),
    (-34.902, 2.0, None),
    (0.0, 0.5, 1.517),
    (0.0, 2.51, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.13, None),  # 16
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
