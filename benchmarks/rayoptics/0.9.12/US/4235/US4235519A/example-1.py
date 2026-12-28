"""US4235519A/example-1: camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.127, 5.07, (1.60729, 59.4)),  # 1
    (45.992, 12.54, None),
    (97.715, 10.21, (1.72, 50.2)),
    (369.75, 7.62, None),
    (-856.45, 3.38, (1.54869, 45.6)),  # 5
    (71.127, 17.65, None),
    (132.11, 7.72, (1.7725, 49.6)),
    (9675.6, 0.56, None),
    (219.29, 16.88, (1.8061, 40.9)),  # 9: stop
    (-56.941, 4.44, (1.59551, 39.2)),  # 10
    (-608.61, 19.38, None),
    (-88.811, 7.8, (1.72825, 28.5)),
    (151.61, 4.2, None),
    (-236.92, 2.82, (1.80518, 25.4)),
    (524.56, 10.42, (1.7725, 49.6)),  # 15
    (-72.31, 0.56, None),
    (1536.1, 7.76, (1.7725, 49.6)),
    (-130.13, 102.74, None),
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
