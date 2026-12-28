"""US4720183A/table-2: eyepiece, 8 elements, 15.695 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.695 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-89.0778, 3.39, (1.53172, 48.76)),  # 1: stop
    (39.1137, 4.25, None),
    (-178.1556, 5.90193, (1.84666, 23.83)),
    (-32.29746, 14.11468, None),
    (-20.4, 14.99428, (1.64769, 33.85)),  # 5
    (107.188, 9.92191, None),
    (-34.4176, 11.13354, (1.62041, 60.32)),
    (-24.3384, 0.41, None),
    (540, 13.2895, (1.62041, 60.32)),
    (-80, 21.859, None),  # 10
    (67.6658, 14.6877, (1.62041, 60.32)),
    (-92, 0.41, None),
    (28.174, 12.9568, (1.62041, 60.32)),
    (-61.5188, 1.29, (1.84666, 23.83)),
    (80, 17.969, None),  # 15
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
