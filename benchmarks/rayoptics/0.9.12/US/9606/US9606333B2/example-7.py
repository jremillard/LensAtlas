"""US9606333B2/example-7: microscope relay lens, 8 elements, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.97
OBJECT_DISTANCE = 81

ROWS = [  # radius (0 is flat), thickness, index
    (-797.8562, 7.59, 1.45852),  # 1
    (-69.2105, 77.0, None),
    (-42.8875, 15.48, 1.8061),
    (-61.0692, 0.5, None),
    (470.0948, 9.91, 1.65412),  # 5
    (94.8706, 7.96, 1.43875),
    (-69.7167, 82.19, None),
    (0.0, -12.19, None),
    (38.3528, 10.0, 1.43875),
    (-55.3767, 10.54, 1.6134),  # 10
    (-365.8312, 0.1, None),
    (32.6608, 5.0, 1.7859),
    (0.0, 1.92, 1.741),
    (22.5964, 116.48, None),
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(float(lens.m))
out["image"] = float(lens.img_dist)
print(json.dumps(out))
