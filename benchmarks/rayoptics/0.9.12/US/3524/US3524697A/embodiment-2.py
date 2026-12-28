"""US3524697A/embodiment-2: fisheye lens, 11 elements, 10 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 10 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (204.583, 10.2, (1.5168, 64.2)),  # 1
    (83.879, 43.0, None),
    (112.709, 5.7, (1.61272, 58.6)),
    (38.564, 31.1, None),
    (113.858, 4.9, (1.62041, 60.3)),  # 5
    (18.167, 19.6, None),
    (-84.202, 1.6, (1.48848, 70.3)),
    (21.757, 5.7, (1.7847, 26)),
    (-409.165, 1.6, (1.76764, 46.5)),
    (75.696, 4.1, None),  # 10
    (0.0, 2.5, (1.51743, 58.5)),
    (0.0, 4.1, None),
    (0.0, 4.1, None),  # 13: stop
    (-4091.653, 7.2, (1.78477, 26)),
    (18.822, 14.3, (1.74443, 49.4)),  # 15
    (-71.604, 0.2, None),
    (-388.707, 6.1, (1.76764, 46.5)),
    (-36.825, 21.9, None),
    (81.833, 3.3, (1.78485, 26)),
    (27.209, 22.1, (1.62041, 60.3)),  # 20
    (-83.108, 22.8594, None),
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
