"""US6069744A/example-3: microscope objective, 20 elements, 0.72 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.152

ROWS = [  # radius (0 is flat), thickness, index
    (-4.2382, 0.6747, 1.6779),  # 1
    (2.707, 1.186, 1.60342),
    (-2.7758, 0.4526, None),
    (-3.884, 0.9608, 1.883),
    (3.1922, 1.8576, None),  # 5
    (-5.6395, 1.4631, 1.74),
    (-2.223, 0.9701, 1.6779),
    (11.568, 1.4142, 1.80518),
    (-6.0551, 3.1932, None),
    (-16.367, 1.2828, 1.6445),  # 10
    (10.6834, 1.4988, None),
    (-12.3214, 0.9859, 1.7185),
    (18.3504, 3.4847, 1.43875),
    (-9.1196, 0.2174, None),
    (16.8186, 6.0075, 1.43875),  # 15
    (-10.2358, 2.6912, 1.6134),
    (-16.8332, 0.2005, None),
    (66.1818, 1.1777, 1.6134),
    (12.6854, 10.971, 1.43875),
    (-10.0304, 1.6557, 1.6134),  # 20
    (-28.0652, 0.3368, None),
    (30.3386, 5.9468, 1.43875),
    (-20.4975, 1.9449, 1.6134),
    (21.7432, 6.9297, 1.43875),
    (-23.7183, 0.1788, None),  # 25
    (27.5994, 3.9778, 1.56907),
    (-158.2936, 0.24, None),
    (13.6085, 3.5646, 1.56907),
    (27.4726, 0.3481, None),
    (8.9845, 2.9917, 1.883),  # 30
    (13.5691, 6.0, None),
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
