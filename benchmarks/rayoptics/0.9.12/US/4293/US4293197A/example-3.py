"""Camera lens, 8 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (28.87, 3.79, 1.497),  # 1
    (-336.14, 0.03, None),
    (25.35, 2.77, 1.497),
    (123.26, 2.07, None),
    (-595.13, 1.68, 1.8061),  # 5
    (24.55, 0.03, None),
    (14.33, 3.56, 1.497),
    (54.26, 15.05, None),
    (-14.66, 1.05, 1.7725),
    (8.14, 0.0, None),  # 10
    (8.14, 1.8, 1.58144),
    (-27.32, 11.48, None),
    (-13.33, 0.69, 1.816),
    (-381.73, 0.59, None),
    (45.68, 1.6, 1.71736),  # 15
    (-21.49, 13.157075, None),  # 16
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
