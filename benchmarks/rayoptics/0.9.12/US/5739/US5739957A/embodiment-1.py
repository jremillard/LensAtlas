"""US5739957A/embodiment-1: microscope objective, 11 elements, 1.8 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius (0 is flat), thickness, index
    (-7.7597, 1.98, 1.50378),  # 1
    (6.3963, 3.55, 1.58144),
    (-14.433, 17.79, None),
    (-62.495, 1.19, 1.6779),
    (5.017, 4.8, 1.43389),  # 5
    (-4.993, 1.31, 1.58144),
    (-9.6, 0.3, None),
    (6.824, 4.94, 1.43389),
    (-6.124, 1.19, 1.53172),
    (4.675, 3.67, 1.43389),  # 10
    (-12.019, 0.19, None),
    (3.964, 2.6, 1.497),
    (30.686, 0.15, None),
    (1.564, 1.55, 1.7865),
    (1.086, 0.41, 1.51633),  # 15
    (0.0, 0.14, 1.515),
    (0.0, 0.17, 1.523),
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
