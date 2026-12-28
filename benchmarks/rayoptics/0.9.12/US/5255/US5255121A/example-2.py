"""US5255121A/example-2: eyepiece, 7 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.12499

ROWS = [  # radius (0 is flat), thickness, index
    (69.0304, 6.9, 1.84666),  # 1
    (36.5646, 5.9, None),
    (-177.6991, 6.9, 1.84666),
    (-50.2481, 8.001, None),
    (0.0, 14.5, None),  # 5
    (-65.5582, 2.6, 1.84666),
    (97.1595, 4.3, None),
    (327.7812, 6.7, 1.755),
    (-39.7932, 0.2, None),
    (76.7099, 5.5, 1.816),  # 10
    (-129.2774, 0.15, None),
    (25.6909, 7.8, 1.755),
    (-189.6563, 2.0, 1.84666),
    (39.6789, 19.26226, None),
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
