"""US12693507B2/example-1: microscope objective, 17 elements, 3.34 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.684

ROWS = [  # radius (0 is flat), thickness, index
    (8.336, 5.0, 1.8),  # 1
    (-12.514, 0.85, 1.66382),
    (-74.32, 0.9, 1.7),
    (4.497, 3.01, None),
    (-3.61, 7.24, 1.85026),  # 5
    (-68.128, 4.26, 1.43425),
    (-7.224, 0.2, None),
    (-15.117, 0.85, 1.73211),
    (29.055, 4.7, 1.43425),
    (-12.668, 0.9, None),  # 10
    (24.461, 7.53, 1.43385),
    (-11.28, 0.85, 1.7432),
    (-27.743, 0.2, None),
    (31.348, 2.18, 1.79504),
    (58.693, 0.2, None),  # 15
    (14.74, 8.17, 1.43385),
    (-21.429, 0.6, 1.673),
    (50.85, 0.2, None),
    (14.628, 7.11, 1.49782),
    (-16.911, 0.95, 1.55298),  # 20
    (-103.938, 0.2, None),
    (6.923, 3.36, 1.49782),
    (9.727, 0.15, None),
    (3.746, 3.44, 1.95375),
    (2.033, 0.7, 1.4585),  # 25
    (0.0, 0.1, 1.39847),
    (0.0, 0.17, 1.52439),
    (0.0, 0.23, 1.39847),
    (0.0, 0.0, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
