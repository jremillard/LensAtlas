"""US11199687B2/objective-4: microscope objective, 12 elements, 8.9988 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 15.298

ROWS = [  # radius (0 is flat), thickness, index
    (12.7409, 2.9988, 1.74341),  # 1
    (21.0854, 1.3242, None),
    (13.4504, 2.6098, 1.69841),
    (8.3089, 5.0, None),
    (-10.9614, 1.1435, 1.64132),  # 5
    (67.6, 4.1074, 1.43985),
    (-16.3026, 0.2492, None),
    (29.7436, 5.9691, 1.43985),
    (-9.93, 1.0, 1.69841),
    (-22.7822, 0.9421, None),  # 10
    (15.2057, 4.7007, 1.43985),
    (-15.2557, 1.0, 1.64132),
    (11.6092, 6.0293, 1.43985),
    (-27.1383, 1.7119, None),
    (20.2765, 2.7596, 1.59446),  # 15
    (-33.4843, 0.2469, None),
    (5.2556, 3.1935, 1.59446),
    (9.0625, 0.2458, None),
    (6.4593, 3.4603, 1.69841),
    (2.8204, 0.6993, None),  # 20
    (0.0, 0.17, 1.52626),
    (0.0, 0.0, None),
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
