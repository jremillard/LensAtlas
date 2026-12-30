"""Lens for a micromirror projector: projection lens for copying at 1/7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 502.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (55.179, 3.0, 1.4931),  # 1
    (32.871, 5.0, None),
    (49.759, 3.0, 1.4931),
    (-225.536, 1.0, None),
    (16.338, 4.4, 1.618),  # 5
    (36.055, 1.9, 1.54072),
    (14.631, 7.7, None),
    (0.0, 14.7, None),
    (-12.34, 1.9, 1.54072),
    (104.809, 2.4, None),  # 10
    (258.924, 4.4, 1.4931),
    (-23.4, 1.0, None),
    (-47.793, 4.0, 1.4931),
    (-22.46, 0.5, None),
    (-172.048, 3.5, 1.4931),  # 15
    (-57.91, 1.5, None),
    (782.234, 3.5, 1.4931),
    (-96.762, 23.87, None),
    (0.0, 32.5, 1.5168),
    (0.0, 4.0, None),  # 20
    (0.0, 3.0, 1.50847),
    (0.0, 0.4960945, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
