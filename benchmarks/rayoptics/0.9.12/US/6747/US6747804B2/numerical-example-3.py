"""US6747804B2/numerical-example-3: microscope objective, 17 elements, 1.8 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius (0 is flat), thickness, index
    (6.3179, 3.1811, 1.74951),  # 1
    (41.8846, 3.9078, 1.6779),
    (2.3836, 1.8441, None),
    (-2.0026, 0.8271, 1.6134),
    (79.3151, 0.8087, None),  # 5
    (-13.1075, 0.9191, 1.6134),
    (25.7035, 4.01, 1.497),
    (-4.5, 0.1, None),
    (-21.1248, 0.8, 1.51633),
    (6.7842, 4.9518, 1.43875),  # 10
    (-8.7339, 0.0951, None),
    (254.561, 1.1839, 1.741),
    (25.6719, 4.1862, 1.43875),
    (-6.7728, 1.2952, 1.741),
    (-20.7027, 0.1994, None),  # 15
    (18.3157, 2.7796, 1.43875),
    (-50.2046, 0.1, None),
    (10.8485, 4.799, 1.43875),
    (-19.1643, 1.0, 1.741),
    (8.4952, 4.811, 1.43875),  # 20
    (-12.2913, 0.1, None),
    (5.926, 3.7327, 1.43875),
    (70.9829, 0.1081, None),
    (2.4628, 2.8, 1.755),
    (1.566, 0.5, 1.51633),  # 25
    (0.0, 0.15, 1.51548),
    (0.0, 0.17, 1.521),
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
