"""US9606333B2/example-6: microscope relay lens, 8 elements, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.55
OBJECT_DISTANCE = 65.89

ROWS = [  # radius (0 is flat), thickness, index
    (-65.5127, 15.0, 1.45852),  # 1
    (-33.3857, 33.5, None),
    (-19.3051, 16.67, 1.8061),
    (-39.3033, 0.5, None),
    (-1044.0235, 12.33, 1.6134),  # 5
    (67.8995, 8.64, 1.43875),
    (-34.8335, 179.11, None),
    (0.0, -109.1, None),
    (59.2425, 8.05, 1.43875),
    (-53.3221, 6.0, 1.6134),  # 10
    (-171.9572, 1.03, None),
    (39.9633, 10.03, 1.7859),
    (0.0, 6.02, 1.741),
    (26.3873, 109.27, None),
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
