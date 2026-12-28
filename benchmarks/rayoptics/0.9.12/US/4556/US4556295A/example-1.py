"""US4556295A/example-1: telephoto lens, 10 elements, 195 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 195 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.184, 8.578, (1.618, 63.4)),  # 1
    (639.967, 0.2, None),
    (39.074, 9.039, (1.43387, 95.2)),
    (-476.693, 1.313, None),
    (-256.327, 3.19, (1.834, 37.2)),  # 5
    (35.458, 0.15, None),
    (23.142, 8.41, (1.43387, 95.2)),
    (131.889, 13.474, None),
    (-235.363, 1.7, (1.804, 46.6)),
    (13.838, 5.876, (1.6398, 34.5)),  # 10
    (-39.056, 1.876, None),  # 11: stop
    (-30.538, 1.38, (1.804, 46.6)),
    (26.996, 4.514, (1.5927, 35.3)),
    (-21.918, 1.883, None),
    (-16.202, 1.36, (1.804, 46.6)),  # 15
    (-96.073, 10.558, None),
    (52.324, 3.433, (1.48749, 70.1)),
    (-1000, 40.113, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
