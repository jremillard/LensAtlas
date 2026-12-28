"""US11402619B2/objective-4: microscope objective, 15 elements, 2.999 mm, NA 1.405. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 8.42719

ROWS = [  # radius (0 is flat), thickness, index
    (7.781, 3.9792, 1.74341),  # 1
    (140.6625, 2.0803, None),
    (-17.0513, 0.5, 1.77621),
    (4.4778, 2.811, None),
    (-3.3168, 3.0171, 1.83945),  # 5
    (-24.0937, 3.4278, 1.57098),
    (-6.2659, 0.15, None),
    (-323.1524, 2.3897, 1.57098),
    (-12.0653, 0.15, None),
    (87.9248, 0.5, 1.61664),  # 10
    (7.6204, 6.8839, 1.43986),
    (-9.3245, 0.5, 1.64132),
    (-38.6809, 0.15, None),
    (12.1859, 5.481, 1.43986),
    (-16.2973, 0.5, 1.64132),  # 15
    (11.3345, 4.8603, 1.43986),
    (-42.8022, 0.15, None),
    (25.4964, 3.78, 1.49846),
    (-20.1909, 0.15, None),
    (14.3302, 1.8577, 1.57098),  # 20
    (56.441, 0.15, None),
    (4.0613, 5.262, 1.83945),
    (1.3511, 0.54, 1.51825),
    (0.0, 0.18, 1.51793),
    (0.0, 0.17, 1.52626),  # 25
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
