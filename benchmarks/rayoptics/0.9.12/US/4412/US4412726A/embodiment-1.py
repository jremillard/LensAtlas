"""US4412726A/embodiment-1: fisheye lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.7745, 0.1299, (1.713, 53.93)),  # 1
    (0.8821, 0.5688, None),
    (1.6822, 0.0938, (1.618, 63.38)),
    (0.8064, 0.3313, None),
    (1.6265, 0.4838, (1.59551, 39.23)),  # 5
    (-0.7284, 0.0969, (1.6228, 56.98)),
    (8.3331, 0.05, None),
    (7.6334, 0.1875, (1.805, 40.97)),
    (0.0, 0.0806, None),
    (0.0, 0.0938, (1.581, 41)),  # 10
    (0.0, 0.1, None),
    (0.0, 0.1413, None),  # 12: stop
    (-2.8724, 0.05, (1.5927, 35.29)),
    (2.8034, 0.25, (1.6405, 60.08)),
    (-1.1513, 0.0063, None),  # 15
    (3.2583, 0.2919, (1.48749, 70.15)),
    (-0.8827, 0.0913, (1.80518, 25.43)),
    (-1.7116, 2.324, None),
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
