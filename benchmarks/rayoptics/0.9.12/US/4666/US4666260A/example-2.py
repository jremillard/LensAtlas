"""US4666260A/example-2: telephoto lens, 10 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 200 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (94.377, 5.0, (1.48749, 70.1)),  # 1
    (336.126, 0.5, None),
    (54.902, 9.41, (1.497, 81.6)),
    (1688.359, 0.5, None),
    (42.87, 6.82, (1.497, 81.6)),  # 5
    (88.834, 2.87, None),
    (151.135, 2.8, (1.58921, 41.1)),
    (30.207, 10.12, None),
    (-67.785, 2.5, (1.63636, 35.4)),  # 9: stop
    (-507.714, 3.44, (1.7725, 49.7)),  # 10
    (-106.866, 0.2, None),
    (126.104, 3.67, (1.7725, 49.7)),
    (-1147.187, 7.38, None),
    (-225.398, 2.83, (1.80518, 25.4)),
    (-69.096, 0.1, None),  # 15
    (-81.029, 5.5, (1.7725, 49.7)),
    (51.45, 40.65, None),
    (86.766, 5.0, (1.51633, 64.1)),
    (-378.356, 75.9061, None),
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
