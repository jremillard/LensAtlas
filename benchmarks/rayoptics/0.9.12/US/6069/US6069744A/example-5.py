"""US6069744A/example-5: microscope objective, 16 elements, 1.2 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.56

ROWS = [  # radius (0 is flat), thickness, index
    (-6.5, 0.5, 1.7432),  # 1
    (2.3996, 2.0, 1.64769),
    (-3.9682, 2.9474, None),
    (-3.537, 0.5, 1.51633),
    (6.3325, 4.6383, None),  # 5
    (-3.858, 2.3538, 1.83481),
    (-9.2424, 6.4929, 1.84666),
    (-7.5299, 3.6928, None),
    (-18.8951, 1.2645, 1.74),
    (12.6963, 8.5, 1.43875),  # 10
    (-7.2754, 1.4, 1.7185),
    (-18.6208, 0.2, None),
    (405.412, 5.2, 1.43875),
    (-15.3915, 0.2, None),
    (279.5065, 2.0, 1.6134),  # 15
    (15.2716, 6.8, 1.43875),
    (-39.5687, 0.2, None),
    (20.2299, 6.8, 1.43875),
    (-25.716, 2.2, 1.6134),
    (21.9873, 6.4, 1.43875),  # 20
    (-22.8457, 0.2, None),
    (20.0956, 2.7, 1.834),
    (40.5426, 0.2, None),
    (7.1454, 3.0, 1.834),
    (8.0159, 8.0, None),  # 25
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
