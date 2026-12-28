"""US5325234A/example-1: telephoto lens, 9 elements, 195 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 195 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.283, 7.51, (1.48749, 70.2)),  # 1
    (1503.159, 0.2, None),
    (54.297, 11.71, (1.497, 81.6)),
    (230.272, 2.24, None),
    (44.263, 8.97, (1.497, 81.6)),  # 5
    (99.345, 1.48, None),
    (168.332, 2.5, (1.60342, 38)),
    (31.986, 22.81, None),
    (84.712, 3.96, (1.48749, 70.2)),
    (272.962, 4.55, None),  # 10
    (0.0, 0.0, None),  # 11: stop
    (1135.179, 5.16, (1.7495, 35.3)),
    (-40.47, 2.0, (1.7, 48.1)),
    (40.47, 26.32, None),
    (-46.838, 2.0, (1.78472, 25.7)),  # 15
    (-63.487, 3.18, None),
    (91.139, 4.4, (1.54814, 45.8)),
    (-91.139, 67.5, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
