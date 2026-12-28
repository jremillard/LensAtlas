"""US11067782B2/embodiment-3: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (14.4571, 3.3935, 1.43875),  # 1
    (110.8752, 0.1757, None),
    (11.157, 3.9573, 1.43875),
    (-276.1137, 3.281, 1.51633),
    (6.0876, 7.1231, None),  # 5
    (-8.2867, 4.2268, 1.51633),
    (8.5084, 4.2866, 1.43875),
    (-19.4509, 1.7691, None),
    (16.6386, 4.2671, 1.43875),
    (-17.8381, 0.1932, None),  # 10
    (24.9974, 2.8123, 1.43875),
    (-43.1423, 3.11, None),
    (8.5666, 3.1063, 1.497),
    (-10.1112, 4.2268, 1.61336),
    (10.4635, 3.0308, None),  # 15
    (0.0, 0.17, 1.52397),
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
