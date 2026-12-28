"""US3524697A/embodiment-1: fisheye lens, 9 elements, 10 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 10 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.722, 4.5, (1.61272, 58.6)),  # 1
    (30.356, 24.5, None),
    (89.627, 3.9, (1.62041, 60.3)),
    (14.301, 15.5, None),
    (-66.282, 1.3, (1.48848, 70.3)),  # 5
    (17.127, 5.8, (1.7847, 26)),
    (59.586, 3.2, None),
    (0.0, 1.9, (1.51743, 58.5)),
    (0.0, 4.0, None),
    (0.0, 2.4, None),  # 10: stop
    (-3220.849, 5.6, (1.78477, 26)),
    (14.816, 11.3, (1.74372, 45)),
    (-56.365, 0.2, None),
    (-305.981, 4.8, (1.76764, 46.5)),
    (-28.988, 17.2, None),  # 15
    (64.417, 2.6, (1.78485, 26)),
    (22.224, 17.4, (1.6223, 53.1)),
    (-69.508, 17.8604, None),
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
