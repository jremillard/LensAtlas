"""US9606333B2/example-8: microscope relay lens, 9 elements, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.33
OBJECT_DISTANCE = 64.61

ROWS = [  # radius (0 is flat), thickness, index
    (-577.5053, 5.0, 1.497),  # 1
    (-44.6177, 4.92, 1.65412),
    (-49.518, 77.0, None),
    (-17.3924, 16.54, 1.8061),
    (-26.3387, 0.5, None),  # 5
    (-305.9676, 10.12, 1.65412),
    (56.2914, 7.95, 1.43875),
    (-49.1772, 50.48, None),
    (0.0, 19.52, None),
    (61.8189, 8.0, 1.43875),  # 10
    (-58.1592, 6.0, 1.6134),
    (-154.0789, 1.0, None),
    (55.4299, 10.0, 1.7859),
    (0.0, 6.0, 1.741),
    (37.1094, 116.45, None),  # 15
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
