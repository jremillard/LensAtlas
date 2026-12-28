"""US5502596A/example-3: microscope objective, 13 elements, 4.5 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius (0 is flat), thickness, index
    (8.2093, 4.2, 1.726),  # 1
    (-24.9475, 1.0, 1.51633),
    (4.8304, 5.6084, None),
    (-3.5017, 2.29, 1.52944),
    (19.6935, 6.4306, 1.56907),  # 5
    (-7.2541, 0.4, None),
    (-12.1356, 1.0, 1.52944),
    (8.4245, 5.7, 1.43875),
    (-10.3432, 0.2, None),
    (22.3301, 1.7, 1.6134),  # 10
    (11.3256, 6.3, 1.43875),
    (-9.4123, 1.0, 1.6134),
    (-67.0214, 0.2, None),
    (9.9807, 3.5, 1.497),
    (182.1012, 0.334, None),  # 15
    (6.001, 3.0, 1.56907),
    (13.6805, 0.1756, None),
    (3.58, 3.2, 1.7865),
    (0.9827, 0.8, 1.51633),
    (0.0, 0.1553, 1.51548),  # 20
    (0.0, 0.17, 1.523),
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
