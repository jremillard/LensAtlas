"""US3659923A/example-1: microscope objective, 9 elements, 1.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-8.616, 1.807, (1.61328, 44.3)),  # 1: stop
    (5.45, 2.134, (1.75496, 27.58)),
    (0.0, 13.289, None),
    (-72.3, 5.346, (1.48651, 84.47)),
    (-5.229, 1.2, (1.80491, 25.43)),  # 5
    (-14.18, 0.05, None),
    (9.862, 5.19, (1.48651, 84.47)),
    (-7.981, 1.2, (1.80491, 25.43)),
    (-13.14, 0.3, None),
    (8.166, 1.98, (1.6055, 43.93)),  # 10
    (13.14, 0.02, None),
    (3.678, 1.85, (1.6055, 43.93)),
    (5.277, 0.02, None),
    (2.155, 2.75, (1.517, 64.5)),
    (0.0, 0.2043, None),  # 15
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
