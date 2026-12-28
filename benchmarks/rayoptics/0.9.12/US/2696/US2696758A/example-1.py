"""US2696758A/example-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (341.16, 20.96, (1.6751, 32.3)),  # 1
    (2877.39, 1.06, None),
    (350.66, 5.24, (1.6204, 60.2)),
    (66.65, 111.46, None),
    (135.69, 15.72, (1.6204, 60.2)),  # 5
    (-323.65, 0.53, None),
    (72.7, 15.33, (1.6204, 60.2)),
    (197.31, 4.069, None),
    (0.0, 5.711, None),  # 9: stop
    (-83.71, 2.22, (1.6287, 35.3)),  # 10
    (64.93, 7.03, None),
    (323.65, 8.9, (1.6204, 60.2)),
    (-54.08, 135.08, None),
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
