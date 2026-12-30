"""Camera lens, 8 elements, 78.93 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (110.66, 3.5, 1.713),  # 1
    (48.636, 5.97, None),
    (82.367, 10.48, 1.51742),
    (-189.661, 0.18, None),
    (140.095, 2.5, 1.7725),  # 5
    (23.552, 7.55, 1.80518),
    (31.533, 41.81, None),
    (0.0, 18.23, None),
    (51.71, 7.0, 1.51633),
    (88.486, 11.85, None),  # 10
    (-239.017, 2.5, 1.834),
    (56.551, 12.29, 1.51633),
    (-59.084, 0.2, None),
    (198.283, 7.96, 1.51633),
    (-88.221, 186.084966, None),  # 15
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
