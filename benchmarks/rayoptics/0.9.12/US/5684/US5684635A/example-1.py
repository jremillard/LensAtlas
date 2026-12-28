"""US5684635A/example-1: eyepiece, 8 elements, 16.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.964, 2.0, (1.51742, 52.4)),  # 1: stop
    (18.727, 7.55, None),
    (-45.353, 13.65, (1.713, 53.8)),
    (-20.641, 3.85, None),
    (-19.165, 2.5, (1.80518, 25.4)),  # 5
    (272.02, 16.45, (1.713, 53.8)),
    (-26.859, 0.2, None),
    (267.389, 6.2, (1.6968, 55.5)),
    (-86.144, 0.2, None),
    (44.066, 5.55, (1.6968, 55.5)),  # 10
    (126.573, 0.2, None),
    (34.141, 2.0, (1.84666, 23.8)),
    (16.443, 10.0, (1.7725, 49.6)),
    (52.555, 17.7981, None),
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
