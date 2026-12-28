"""US11048071B2/embodiment-2: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (13.7625, 3.5314, 1.43875),  # 1
    (195.0855, 0.2273, None),
    (10.1943, 4.1702, 1.43875),
    (-71.5741, 2.9004, 1.51633),
    (5.2712, 5.7127, None),  # 5
    (-7.2585, 4.4914, 1.51633),
    (9.1271, 4.8105, 1.43875),
    (-12.838, 1.6875, None),
    (18.5105, 4.4917, 1.43875),
    (-14.7711, 0.2048, None),  # 10
    (18.6394, 2.8128, 1.43875),
    (-126.8294, 0.2018, None),
    (10.5622, 3.4815, 1.497),
    (-12.2083, 4.2261, 1.61336),
    (8.3949, 3.714, None),  # 15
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
out["fg1"] = float(build(ROWS[5:15]).fl_obj)
out["fg2"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
