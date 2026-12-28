"""US3844640A/example-1: camera lens, 8 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7781, 0.1941, (1.7234, 37.9)),  # 1
    (1.9389, 0.004, None),
    (1.0004, 0.0639, (1.5163, 64)),
    (0.3198, 0.3317, None),
    (81.3104, 0.0833, (1.8052, 25.4)),  # 5
    (0.7185, 0.0157, None),
    (0.7053, 0.1441, (1.8061, 40.8)),
    (-1.3701, 0.0285, (1.699, 30.1)),
    (-1.9958, 0.04784, None),
    (0.0, 0.08686, None),  # 10: stop
    (-0.8004, 0.1247, (1.7174, 29.5)),
    (4.5543, 0.04, None),
    (-1.74, 0.111, (1.7292, 54.6)),
    (-0.5547, 0.0029, None),
    (2.6372, 0.0833, (1.6968, 55.6)),  # 15
    (-1.601, 1.1338, None),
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
