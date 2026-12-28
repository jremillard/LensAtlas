"""US7173776B2/embodiment-1: fisheye lens, 10 elements, 2.96 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 2.96 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.707, 1.8, (1.51633, 64.1)),  # 1
    (15.733, 3.97, None),
    (24.769, 1.2, (1.7725, 49.6)),
    (10.615, 3.26, None),
    (16.814, 1.0, (1.7725, 49.6)),  # 5
    (7.735, 4.18, None),
    (121.674, 6.73, (1.69895, 30.1)),
    (-8.589, 1.18, (1.72916, 54.7)),
    (10.821, 0.87, None),
    (25.355, 7.13, (1.7552, 27.5)),  # 10
    (-25.355, 3.328, None),
    (0.0, 4.842, None),  # 12: stop
    (310.905, 1.04, (1.84666, 23.8)),
    (10.209, 3.84, (1.72916, 54.7)),
    (-21.803, 0.1, None),  # 15
    (25.683, 3.61, (1.48749, 70.2)),
    (-25.683, 1.49, None),
    (13.401, 3.48, (1.48749, 70.2)),
    (15471.231, 8.86, None),
    (0.0, 1.75, (1.51633, 64.1)),  # 20
    (0.0, -0.0025, None),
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
