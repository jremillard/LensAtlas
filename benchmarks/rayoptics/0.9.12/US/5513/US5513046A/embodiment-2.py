"""Camera lens, 6 elements, 7.77 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.39  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (15.566, 4.76, 1.8),  # 1
    (70.744, 0.5, None),
    (42.143, 2.0, 1.8),
    (4.724, 8.22, None),
    (-33.15, 3.84, 1.77557),  # 5
    (-10.018, 7.69, None),
    (-132.31, 0.8, 1.84666),
    (8.996, 4.37, 1.79992),
    (-19.934, 0.15, None),
    (12.98, 3.12, 1.8),  # 10
    (43.657, 1.0, None),
    (0.0, 4.0, 1.5168),
    (0.0, 5.694182, None),  # 13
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
