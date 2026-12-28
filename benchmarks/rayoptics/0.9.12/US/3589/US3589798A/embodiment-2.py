"""US3589798A/embodiment-2: fisheye lens, 10 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.5832, 0.13, (1.6204, 60.3)),  # 1
    (1.187, 0.4909, None),
    (2.4787, 0.12, (1.6176, 52.7)),
    (1.0464, 0.4784, None),
    (-2.7105, 0.1, (1.6205, 60.3)),  # 5
    (4.2057, 0.4701, (1.7495, 34.9)),
    (-3.229, 0.009, None),
    (2.1747, 0.4745, (1.733, 28.2)),
    (0.0, 0.1, None),
    (0.0, 0.0933, (1.5994, 40.8)),  # 10
    (0.0, 0.0981, None),
    (0.0, 0.2, None),  # 12: stop
    (-1.7075, 0.3381, (1.6214, 61.2)),
    (-0.6079, 0.1481, (1.733, 28.2)),
    (-1.3408, 0.009, None),  # 15
    (-8.0756, 0.085, (1.74, 37.5)),
    (1.6141, 0.395, (1.5688, 56)),
    (-2.045, 0.009, None),
    (3.3647, 0.285, (1.5168, 64.2)),
    (-3.5348, 2.27, None),  # 20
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
