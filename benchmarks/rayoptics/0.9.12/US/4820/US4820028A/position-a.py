"""Zoom lens with an elastic lens that keeps the focus, wide end, f = 1.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.051  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (9.041, 0.235, 1.805),  # 1
    (4.214, 0.883, 1.516),
    (-14.61, 0.013, None),
    (4.0, 0.541, 1.603),
    (25.089, 0.094, None),  # 5
    (18.52, 0.106, 1.773),
    (1.623, 0.387, None),
    (-2.015, 0.097, 1.697),
    (2.015, 0.284, 1.847),
    (-37.466, 3.048, None),  # 10
    (-1.992, 0.047, 1.565),
    (0.0, 0.04, 1.697),
    (-19.477, 0.384, None),
    (12.026, 0.417, 1.697),
    (-2.363, 0.097, None),  # 15
    (2.452, 0.417, 1.564),
    (-7.619, 0.146, None),
    (-2.626, 0.113, 1.847),
    (-19.095, 0.013, None),
    (1.511, 0.532, 1.603),  # 20
    (-36.047, 0.829, None),
    (-2.711, 0.071, 1.834),
    (0.949, 0.245, None),
    (3.31, 0.248, 1.516),
    (-2.109, 0.013, None),  # 25
    (1.221, 0.47, 1.516),
    (-4.062, 0.532, None),
    (0.0, 0.532, 1.516),
    (0.0, 0.0, None),  # 29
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
