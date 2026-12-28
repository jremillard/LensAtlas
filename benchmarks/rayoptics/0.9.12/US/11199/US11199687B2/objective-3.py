"""US11199687B2/objective-3: microscope objective, 10 elements, 8.997 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 14.3952

ROWS = [  # radius (0 is flat), thickness, index
    (10.6108, 3.2279, 1.74341),  # 1
    (18.1664, 0.1901, None),
    (10.608, 2.4864, 1.59143),
    (6.058, 5.0, None),
    (-8.5603, 1.5, 1.64132),  # 5
    (13.7829, 4.9015, 1.43985),
    (-12.2969, 0.2446, None),
    (15.8537, 5.1488, 1.43985),
    (-13.8407, 1.5, 1.64132),
    (13.8407, 5.8149, 1.43985),  # 10
    (-15.8841, 4.7103, None),
    (20.4865, 3.9849, 1.43985),
    (-26.9829, 0.2502, None),
    (7.1646, 3.9975, 1.49846),
    (10.7156, 0.2496, None),  # 15
    (5.1068, 4.8148, 1.59446),
    (3.2576, 1.17, None),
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
out["fg1"] = float(build(ROWS[13:17]).fl_obj)
out["fg2"] = float(build(ROWS[7:13]).fl_obj)
out["fg3"] = float(build(ROWS[0:7]).fl_obj)
print(json.dumps(out))
