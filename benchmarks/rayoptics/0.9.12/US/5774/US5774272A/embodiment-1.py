"""US5774272A/embodiment-1: microscope objective, 9 elements, 100 mm, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius (0 is flat), thickness, index
    (23.164, 4.8, 1.49782),  # 1
    (-68.121, 1.3, 1.6968),
    (248.185, 0.1, None),
    (22.894, 3.2, 1.49782),
    (45.031, 0.1, None),  # 5
    (15.356, 4.2, 1.49782),
    (187.326, 2.5, 1.69911),
    (-46.357, 4.3, 1.67163),
    (8.87, 13.0, None),
    (-8.236, 1.3, 1.74443),  # 10
    (21.8, 3.5, 1.59951),
    (-18.208, 14.0, None),
    (225.481, 3.2, 1.67025),
    (-21.504, 9.0, None),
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
