"""US4204748A/example-2: relay lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 4.89
OBJECT_DISTANCE = 97.726

ROWS = [  # radius (0 is flat), thickness, index
    (86.711, 2.689, 1.68893),  # 1
    (39.276, 5.762, 1.48749),
    (-66.872, 213.43, None),
    (48.194, 4.556, 1.51633),
    (-32.508, 2.42, 1.64769),  # 5
    (-296.368, 0.668, None),
    (24.488, 5.232, 1.6223),
    (-68.46, 2.896, 1.53996),
    (17.498, 77.136, None),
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
