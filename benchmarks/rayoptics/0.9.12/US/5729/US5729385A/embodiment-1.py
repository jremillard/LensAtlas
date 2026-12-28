"""US5729385A/embodiment-1: relay lens, 8 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 9.85
OBJECT_DISTANCE = 197.0

ROWS = [  # radius (0 is flat), thickness, index
    (68.754, 7.73, 1.48749),  # 1
    (-37.568, 3.44, 1.8061),
    (-102.848, 0.697, None),
    (84.31, 6.02, 1.834),
    (-50.71, 3.03, 1.6445),  # 5
    (40.662, 426.734, None),
    (-104.154, 4.2, 1.6134),
    (199.976, 4.0, 1.834),
    (-202.513, 0.5, None),
    (157.532, 4.0, 1.8061),  # 10
    (82.098, 9.78, 1.43875),
    (-134.412, 279.605, None),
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
print(json.dumps(out))
