"""Wide-angle lens, 11 elements, 1 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.8049, 0.3838, 1.48749),  # 1
    (4.7677, 0.0048, None),
    (0.9694, 0.0606, 1.788),
    (0.6688, 0.3717, None),
    (2.8333, 0.0485, 1.788),  # 5
    (0.7392, 0.2424, None),
    (-168.352, 0.1212, 1.72916),
    (-5.0737, 0.0048, None),
    (1.0862, 0.0485, 1.6425),
    (0.5335, 0.202, None),  # 10
    (0.0, 0.0485, 1.51633),
    (0.0, 0.0202, None),
    (1.1477, 0.0404, 1.72),
    (0.5962, 0.4444, 1.64769),
    (-1.0896, 0.0808, None),  # 15
    (-2.1998, 0.4242, 1.72342),
    (-0.5297, 0.0485, 1.80518),
    (2.5968, 0.0404, None),
    (-3.0715, 0.1414, 1.56965),
    (-0.7457, 0.0048, None),  # 20
    (-84.7385, 0.101, 1.60311),
    (-1.3623, 1.936664, None),  # 22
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
print(json.dumps(out))
