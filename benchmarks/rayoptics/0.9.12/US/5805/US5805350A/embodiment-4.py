"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.496, 0.172, 1.697),  # 1
    (6.176, 0.004, None),
    (1.284, 0.132, 1.62041),
    (0.568, 0.235, None),
    (-2.977, 0.054, 1.48749),  # 5
    (0.648, 0.144, None),
    (0.682, 0.075, 1.84666),
    (0.899, 0.662, None),
    (1.456, 0.079, 1.834),
    (-22.228, 0.487, None),  # 10
    (257.377, 0.179, 1.6968),
    (-0.454, 0.084, 1.84666),
    (-1.151, 0.071, None),
    (-1.891, 0.051, 1.68893),
    (9.092, 0.222, None),  # 15
    (-63.796, 0.063, 1.80518),
    (1.826, 0.173, None),
    (26.692, 0.121, 1.72916),
    (-1.993, 0.004, None),
    (2.096, 0.199, 1.7847),  # 20
    (-2.973, 0.147, None),
    (0.0, 0.971, 1.51633),
    (0.0, 0.4344382, None),  # 23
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
