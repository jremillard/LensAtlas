"""US4143944A/example-1: camera lens, 10 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (118, 18.0, (1.7432, 49.4)),  # 1
    (357, 0.86, None),
    (208.2, 3.43, (1.51633, 64.1)),
    (48.1, 25.14, None),
    (257.1, 7.23, (1.51633, 64.1)),  # 5
    (71.6, 11.43, None),
    (102.5, 44.05, (1.8061, 40.9)),
    (-61.9, 8.66, (1.62588, 35.7)),
    (-782.2, 10.07, None),
    (0.0, 9.64, None),  # 10: stop
    (-110.2, 12.43, (1.734, 51.5)),
    (-68.2, 3.43, (1.80518, 25.4)),
    (295.4, 10.0, None),
    (-334.3, 12.43, (1.734, 51.5)),
    (-96, 0.29, None),  # 15
    (-714.7, 11.43, (1.713, 53.9)),
    (-120.5, 2.86, None),
    (442.1, 11.09, (1.757, 47.9)),
    (-359.7, 107.5685, None),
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
