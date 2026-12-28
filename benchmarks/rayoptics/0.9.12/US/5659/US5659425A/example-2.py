"""US5659425A/example-2: microscope objective, 14 elements, 1.8 mm, NA 1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.94

ROWS = [  # radius (0 is flat), thickness, index
    (5.1322, 2.54, 1.80518),  # 1
    (-93.163, 1.7556, 1.74),
    (2.5688, 1.3, None),
    (-7.4439, 1.0, 1.6134),
    (3.0588, 4.9, 1.43875),  # 5
    (-9.2718, 0.2334, None),
    (26.5678, 1.2, 1.6445),
    (6.5046, 5.4, 1.43875),
    (-5.473, 0.9, None),
    (-6.2427, 1.25, 1.74),  # 10
    (11.6721, 4.8, 1.618),
    (-8.8086, 0.2, None),
    (10.1436, 7.3, 1.43875),
    (-10.0151, 1.2, 1.713),
    (126.3986, 5.32, 1.43875),  # 15
    (-11.5611, 0.1997, None),
    (5.1439, 2.45, 1.883),
    (7.6704, 0.1325, None),
    (2.2069, 2.17, 1.883),
    (3.5, 0.51, 1.7865),  # 20
    (0.0, 0.1289, 1.78035),
    (0.0, 0.17, 1.7865),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
