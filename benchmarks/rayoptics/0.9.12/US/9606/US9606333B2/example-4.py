"""US9606333B2/example-4: microscope relay lens, 8 elements, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.207
OBJECT_DISTANCE = 32.55

ROWS = [  # radius (0 is flat), thickness, index
    (-42.7747, 4.1, 1.51633),  # 1
    (-26.9698, 86.46, None),
    (-20.8613, 14.15, 1.67003),
    (-34.3909, 0.1, None),
    (-1261.8995, 15.54, 1.65412),  # 5
    (69.053, 11.93, 1.43875),
    (-38.1823, 54.58, None),
    (0.0, 15.42, None),
    (72.7056, 8.0, 1.43875),
    (-56.1412, 0.0, None),  # 10
    (-55.7831, 6.0, 1.6134),
    (-176.4717, 1.0, None),
    (45.527, 10.0, 1.7859),
    (0.0, 6.0, 1.741),
    (33.8668, 116.5, None),  # 15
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
