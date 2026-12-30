"""Projection lens, 6 elements, 31.3 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.78, 9.13, 1.697),  # 1
    (-42.95, 1.08, None),
    (-30.95, 3.38, 1.57501),
    (11.46, 4.17, None),
    (-11.816, 7.86, 1.8061),  # 5
    (-16.94, 0.3, None),
    (0.0, 0.3, None),
    (24.019, 3.8, 1.497),
    (-52.402, 8.46, None),
    (30.349, 4.75, 1.71736),  # 10
    (14.095, 1.43, None),
    (16.708, 10.74, 1.497),
    (-37.443, 1.47, None),
    (0.0, 20.0, 1.58913),
    (0.0, 6.0, None),  # 15
    (0.0, 1.1, 1.51823),
    (0.0, 3.95, None),
    (0.0, 0.0, None),  # 18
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
