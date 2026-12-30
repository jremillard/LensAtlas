"""Projection lens, 10 elements, 1 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.5146, 0.0358, 1.5814),  # 1
    (0.4546, 0.1286, 1.497),
    (14.025, 0.0017, None),
    (0.4552, 0.0952, 1.7301),
    (1.9178, 0.2448, None),  # 5
    (97.2744, 0.0221, 1.5471),
    (0.2377, 0.0727, None),
    (0.3109, 0.0385, 1.7618),
    (2.3582, 0.0221, None),
    (2.0852, 0.0193, 1.7128),  # 10
    (0.3063, 0.1173, None),
    (-0.2429, 0.0248, 1.678),
    (0.4491, 0.0859, 1.6204),
    (-0.4456, 0.0689, None),
    (3.0482, 0.087, 1.656),  # 15
    (-0.5046, 0.0017, None),
    (0.7529, 0.067, 1.7025),
    (-7.3116, 0.1661, None),
    (0.0, 0.3312, 1.5163),
    (0.0, -0.000297, None),  # 20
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
