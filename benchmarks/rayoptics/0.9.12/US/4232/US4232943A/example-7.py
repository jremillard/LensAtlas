"""Head-up display lens, 8 elements, f/1.104. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (171.49, 6.803, 1.48749),  # 1
    (846.481, 0.363, None),
    (125.746, 13.606, 1.48749),
    (-301.45, 3.628, None),
    (-201.061, 3.447, 1.80518),  # 5
    (-462.319, 87.076, None),
    (60.234, 19.955, 1.713),
    (-464.676, 0.363, None),
    (0.0, 15.42, 1.80518),
    (0.0, 6.794, 1.62096),  # 10
    (0.0, 7.987, None),
    (-73.347, 1.814, 1.69895),
    (110.728, 3.131, None),
    (0.0, 2.5, 1.62041),
    (0.0, 0.0, None),  # 15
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
