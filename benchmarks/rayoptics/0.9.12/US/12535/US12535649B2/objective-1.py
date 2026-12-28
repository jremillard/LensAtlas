"""US12535649B2/objective-1: microscope objective, 13 elements, 3.6 mm, NA 0.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.544

ROWS = [  # radius (0 is flat), thickness, index
    (13.6986, 2.122, 1.7888),  # 1
    (-7.126, 1.21, 1.48749),
    (4.4665, 2.437, None),
    (-2.8444, 2.57, 1.65412),
    (26.5773, 5.033, 1.56907),  # 5
    (-6.0569, 0.2, None),
    (65.9501, 5.189, 1.43875),
    (-6.4582, 1.01, 1.6134),
    (10.2578, 4.207, 1.43875),
    (-22.5186, 0.25, None),  # 10
    (12.1348, 5.904, 1.43875),
    (-14.1869, 2.398, 1.65412),
    (-39.7597, 0.2, None),
    (20.8088, 1.55, 1.6134),
    (7.7306, 5.641, 1.43875),  # 15
    (-44.3339, 0.15, None),
    (10.2529, 2.125, 1.56907),
    (27.1526, 0.2, None),
    (5.4648, 2.262, 1.883),
    (9.406, 4.04, None),  # 20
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
out["fg1"] = float(build(ROWS[10:20]).fl_obj)
out["fg2"] = float(build(ROWS[0:10]).fl_obj)
print(json.dumps(out))
