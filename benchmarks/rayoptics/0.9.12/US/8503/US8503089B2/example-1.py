"""US8503089B2/example-1: eyepiece, 10 elements, 12.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (99, 5.0, (1.5168, 64.103)),  # 1: stop
    (26.4, 5.0, (1.54814, 45.793)),
    (19.8, 8.0, None),
    (-23.6, 5.5, (1.805182, 25.346)),
    (-15.3, 5.0, (1.64, 60.094)),  # 5
    (-50, 20.0, None),
    (-745, 12.0, (1.72916, 54.66)),
    (-70, 35.0, None),
    (-300, 8.0, (1.72916, 54.66)),
    (-72, 0.5, None),  # 10
    (200, 16.0, (1.64, 60.094)),
    (-38.7, 2.5, (1.805182, 25.346)),
    (-109, 0.5, None),
    (36.4, 10.0, (1.72916, 54.66)),
    (118, 0.5, None),  # 15
    (25, 7.5, (1.620409, 60.14)),
    (34, 15.6309, None),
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
