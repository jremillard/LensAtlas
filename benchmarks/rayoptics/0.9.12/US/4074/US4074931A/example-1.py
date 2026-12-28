"""US4074931A/example-1: zoom lens, 7 elements, 36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.498, 1.98, (1.816, 46.8)),  # 1
    (28.292, 10.19, None),
    (-115.896, 1.4, (1.6968, 56.5)),
    (77.925, 3.3, None),
    (54.58, 5.01, (1.77551, 37.8)),  # 5
    (-1879.35, 45.989, None),
    (54.2, 4.99, (1.6968, 56.5)),
    (-159.222, 1.0, None),
    (0.0, 1.0, None),  # 9: stop
    (35.335, 6.49, (1.816, 46.8)),  # 10
    (81.154, 2.6, None),
    (-131.435, 13.24, (1.80518, 25.4)),
    (26.491, 4.19, None),
    (99.329, 3.8, (1.757, 47.9)),
    (-48.129, 44.8451, None),  # 15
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
