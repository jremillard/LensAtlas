"""Enlarging lens for printing plates, 7 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (44.506, 9.212, 1.6031),  # 1
    (120.873, 0.329, None),
    (44.95, 5.264, 1.6031),
    (75.714, 0.329, None),
    (34.01, 2.303, 1.5927),  # 5
    (17.994, 3.948, 1.713),
    (20.178, 24.346, None),
    (-20.661, 2.632, 1.74),
    (-64.297, 0.329, None),
    (-62.544, 5.264, 1.6516),  # 10
    (-30.053, 1.645, None),
    (-96.008, 7.567, 1.757),
    (-37.835, 79.05685, None),  # 13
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
radius, thickness, index = ROWS[5]
out["fa"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
out["f2_over_f1"] = None  # this program cannot calculate it
print(json.dumps(out))
