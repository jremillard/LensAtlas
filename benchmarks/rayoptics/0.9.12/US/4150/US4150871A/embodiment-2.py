"""US4150871A/embodiment-2: microscope objective, 5 elements, 1 mm, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius (0 is flat), thickness, index
    (0.6668, 0.1387, 1.6425),  # 1
    (-36.3549, 0.0289, None),
    (0.4754, 0.2177, 1.62299),
    (1.3245, 0.0127, None),
    (0.0, 0.1332, 1.80518),  # 5
    (0.205, 0.3806, None),
    (-1.1284, 0.1079, 1.64),
    (-0.3588, 0.0296, None),
    (0.5108, 0.0964, 1.755),
    (1.3336, 0.4083, None),  # 10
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
