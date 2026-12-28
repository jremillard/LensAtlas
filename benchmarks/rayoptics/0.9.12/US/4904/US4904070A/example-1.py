"""US4904070A/example-1: telephoto lens, 8 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.513, 4.12, (1.497, 81.6)),  # 1
    (-61.263, 5.68, None),
    (-38.8, 1.02, (1.7432, 49.3)),
    (74.986, 0.17, None),
    (33.257, 3.38, (1.497, 81.6)),  # 5
    (-74.428, 21.09, None),
    (14.955, 0.76, (1.6935, 53.2)),
    (8.818, 2.46, (1.48749, 70.2)),
    (37.668, 7.03, None),
    (-51501.726, 0.67, (1.78472, 25.7)),  # 10
    (-50.118, 0.51, (1.58913, 61.2)),
    (13.345, 9.34, None),
    (0.0, 2.0, None),  # 13: stop
    (-27.743, 0.85, (1.5927, 35.3)),
    (-19.183, 22.2737, None),  # 15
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
