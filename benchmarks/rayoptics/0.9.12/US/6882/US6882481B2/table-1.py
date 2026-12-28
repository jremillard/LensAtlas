"""US6882481B2/table-1: microscope objective, 8 elements, 2 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 5.0121

ROWS = [  # radius (0 is flat), thickness, index
    (5.936084, 4.9991, 1.855096),  # 1
    (5.077138, 4.5744, None),
    (-1.821953, 5.7338, 1.855096),
    (8.9337, 4.9624, 1.487937),
    (-4.679245, 0.0499, None),  # 5
    (77.58103, 1.9936, 1.677639),
    (6.375041, 4.8393, 1.487937),
    (-15.51697, 9.7941, None),
    (9.925674, 3.0, 1.59447),
    (73.32433, 0.05, None),  # 10
    (5.809166, 5.8622, 1.808316),
    (5.209411, 0.05, None),
    (1.277184, 1.6109, 1.554399),
    (0.0, 0.16, 1.518),
    (0.0, 0.17, 1.524576),  # 15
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


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
out["bf"] = float(lens.bfl)
print(json.dumps(out))
