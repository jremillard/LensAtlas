"""US4647161A/embodiment-1: camera lens, 6 elements, 15.957 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 15.957 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.23, 1.33, (1.62041, 60.33)),  # 1
    (18.18, 11.83, None),
    (120, 1.7, (1.63854, 55.42)),
    (13.3, 17.8, None),
    (15.3, 3.2, (1.65446, 33.65)),  # 5
    (70, 8.6, None),
    (0.0, 2.26, None),  # 7: stop
    (47, 3.5, (1.5168, 64.17)),
    (-8.34, 1.55, (1.80518, 25.43)),
    (-22.8, 0.1, None),  # 10
    (-35.7, 1.5, (1.6727, 32.21)),
    (-24, 36.9697, None),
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
