"""US20010006433A1/embodiment-1: zoom lens, 11 elements, 103 mm, f/4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 103 / 4.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (146.86, 5.672, (1.48749, 70.2)),  # 1
    (-310.301, 0.15, None),
    (83.006, 1.9, (1.80518, 25.4)),
    (56.948, 0.184, None),
    (57.774, 6.301, (1.48749, 70.2)),  # 5
    (219.852, 14.662, None),
    (547.113, 1.4, (1.744, 44.8)),
    (18.043, 5.271, (1.80518, 25.4)),
    (57.829, 2.684, None),
    (-53.299, 1.3, (1.804, 46.6)),  # 10
    (141.758, 21.956, None),
    (0.0, 0.75, None),  # 12: stop
    (75.674, 3.777, (1.6516, 58.5)),
    (-75.674, 0.1, None),
    (35.935, 5.354, (1.51633, 64.1)),  # 15
    (-55.726, 1.3, (1.84666, 23.8)),
    (541.889, 42.454, None),
    (65.681, 2.564, (1.80518, 25.4)),
    (-374.379, 3.329, None),
    (-31.064, 1.2, (1.804, 46.6)),  # 20
    (-277.927, 49.7104, None),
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
