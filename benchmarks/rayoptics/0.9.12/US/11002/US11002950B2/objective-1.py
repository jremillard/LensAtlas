"""US11002950B2/objective-1: microscope objective, 12 elements, 45 mm, NA 0.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 25.2

ROWS = [  # radius (0 is flat), thickness, index
    (33.3084, 4.7504, 1.497),  # 1
    (-813.6555, 0.1, None),
    (36.1714, 5.6212, 1.497),
    (-121.6762, 3.7458, 1.48749),
    (69.1104, 0.1, None),  # 5
    (22.236, 7.5166, 1.43875),
    (-67.166, 8.1854, 1.6968),
    (9.0597, 5.6013, None),
    (-17.1025, 1.4027, 1.61336),
    (34.7339, 6.2309, 1.43875),  # 10
    (-18.1966, 0.1, None),
    (31.0716, 3.0956, 1.755),
    (16.3222, 9.3094, 1.497),
    (-9.7269, 5.9111, 1.48749),
    (-17.5309, 0.1, None),  # 15
    (20.8816, 7.6698, 1.6779),
    (15.769, 7.1907, 1.755),
    (20.3849, 5.0, None),
    (0.0, 0.17, 1.521),
    (0.0, 0.0, None),  # 20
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
out["fg1"] = float(build(ROWS[11:18]).fl_obj)
out["fg2"] = float(build(ROWS[5:11]).fl_obj)
out["fg3"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
