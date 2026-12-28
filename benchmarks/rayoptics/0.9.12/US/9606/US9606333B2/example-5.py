"""US9606333B2/example-5: microscope relay lens, 9 elements, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.64
OBJECT_DISTANCE = 97.83

ROWS = [  # radius (0 is flat), thickness, index
    (91.6079, 3.0, 1.43875),  # 1
    (-86.2899, 74.37, None),
    (-18.0627, 16.48, 1.8061),
    (-28.7029, 0.5, None),
    (-310.1102, 3.61, 1.6134),  # 5
    (48.8016, 6.82, 1.43875),
    (-32.1831, 4.37, None),
    (-42.7554, 12.89, 1.51633),
    (-76.1126, 25.09, None),
    (0.0, 32.91, None),  # 10
    (72.7056, 8.0, 1.43875),
    (-56.1412, 0.01, None),
    (-55.7831, 6.0, 1.6134),
    (-176.4717, 1.0, None),
    (45.527, 10.0, 1.7859),  # 15
    (0.0, 6.0, 1.741),
    (33.8668, 116.58, None),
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
