"""US4204748A/example-1: relay lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 4.79
OBJECT_DISTANCE = 95.819

ROWS = [  # radius (0 is flat), thickness, index
    (82.319, 2.774, 1.68893),  # 1
    (38.391, 5.548, 1.51633),
    (-82.918, 211.769, None),
    (53.021, 4.359, 1.51633),
    (-30.961, 2.378, 1.64769),  # 5
    (-260.173, 0.396, None),
    (20.004, 4.359, 1.6223),
    (-185.609, 2.378, 1.53996),
    (15.269, 81.633, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD, OBJECT_DISTANCE)
out = {}
out["m"] = abs(float(lens.m))
out["image"] = float(lens.img_dist)
out["fg1"] = float(build(ROWS[0:3], 1.0).fl_obj)
out["fg2"] = float(build(ROWS[3:9], 1.0).fl_obj)
print(json.dumps(out))
