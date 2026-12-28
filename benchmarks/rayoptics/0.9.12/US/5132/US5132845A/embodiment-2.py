"""US5132845A/embodiment-2: microscope objective, 18 elements, 0.72 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.296

ROWS = [  # radius (0 is flat), thickness, index
    (-5.7289, 1.0, 1.74),  # 1
    (2.0084, 2.2, 1.56907),
    (-2.6413, 0.2, None),
    (-10.5477, 0.8, 1.883),
    (2.9645, 2.0129, None),  # 5
    (-43.9773, 1.8, 1.80518),
    (-3.8832, 0.7, 1.6968),
    (5.1142, 2.0, 1.80518),
    (-11.0011, 4.2413, None),
    (6.3929, 1.0, 1.74),  # 10
    (4.38, 1.8, None),
    (-5.7797, 0.9, 1.74),
    (-73.2428, 2.8, 1.56907),
    (-7.3827, 0.1, None),
    (52.6086, 3.6, 1.43875),  # 15
    (-7.0061, 1.0, 1.6134),
    (-12.3318, 0.5, None),
    (22.9686, 2.5, 1.56907),
    (-24.9602, 0.1, None),
    (10.4918, 2.6, 1.56907),  # 20
    (0.0, 1.05, 1.74),
    (4.9232, 4.7, 1.43875),
    (49.239, 0.1, None),
    (10.0757, 4.52, 1.618),
    (-4.4754, 0.7, 1.6134),  # 25
    (-11.9043, 0.1, None),
    (1.9956, 1.6759, 1.755),
    (2.4339, 0.9, None),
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
