"""US7158310B2/table-9: microscope objective, 13 elements, 4.5 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius (0 is flat), thickness, index
    (6.128, 2.15, 1.738),  # 1
    (8.3897, 2.6201, None),
    (0.0, 1.0, 1.61336),
    (4.7034, 3.4508, None),
    (-6.1718, 1.0, 1.51633),  # 5
    (7.5925, 4.2897, 1.43875),
    (-10.2, 0.2546, None),
    (29.6553, 4.4434, 1.43875),
    (-10.8403, 1.5, 1.61336),
    (-19.026, 0.445, None),  # 10
    (23.7385, 4.5976, 1.43875),
    (-213.8028, 0.3034, None),
    (11.0409, 5.1206, 1.43875),
    (-22.2287, 1.65, 1.61336),
    (0.0, 0.7549, None),  # 15
    (12.4906, 4.0803, 1.43875),
    (-10.2384, 1.5, 1.61336),
    (12.9699, 1.5, None),
    (7.4618, 2.1594, 1.43875),
    (-24.3523, 0.144, None),  # 20
    (3.1784, 3.6194, 1.755),
    (2.7877, 0.35, None),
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
