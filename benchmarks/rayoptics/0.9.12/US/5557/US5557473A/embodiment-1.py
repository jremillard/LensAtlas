"""US5557473A/embodiment-1: camera lens, 6 elements, 28.6 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.6 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.716, 4.1, (1.62374, 47.1)),  # 1
    (611.391, 0.2, None),
    (91.78, 2.0, (1.64, 60)),
    (14.852, 19.99, None),
    (0.0, 1.1, None),  # 5
    (27.266, 8.99, (1.79668, 45.4)),
    (-66.939, 1.5, None),
    (0.0, 3.5, None),  # 8: stop
    (-24.961, 2.0, (1.80458, 25.5)),
    (37.892, 1.2, None),  # 10
    (-48.991, 2.0, (1.713, 54)),
    (-21.07, 0.1, None),
    (127.85, 2.6, (1.7481, 52.3)),
    (-31.25, 38.05, None),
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
