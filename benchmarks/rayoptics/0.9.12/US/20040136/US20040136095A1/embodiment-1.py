"""US20040136095A1/embodiment-1: camera lens, 11 elements, 35.76 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 35.76 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.773, 8.08, (1.7433, 49.2)),  # 1
    (145.341, 0.15, None),
    (50.635, 2.44, (1.84666, 23.8)),
    (21.362, 6.71, None),
    (50.584, 2.04, (1.834, 37.3)),  # 5
    (22.224, 7.08, None),
    (-71.429, 20.95, (1.48749, 70.4)),
    (-50.034, 0.2, None),
    (66.905, 1.33, (1.713, 53.9)),
    (28.05, 0.18, None),  # 10
    (31.476, 17.17, (1.80518, 25.4)),
    (199.466, 3.25, None),
    (0.0, 4.9, None),  # 13: stop
    (-61.313, 7.41, (1.51742, 52.2)),
    (-29.147, 7.82, None),  # 15
    (67.765, 10.22, (1.834, 37.3)),
    (29.528, 16.64, (1.497, 81.5)),
    (-21.25, 0.07, None),
    (-21.658, 2.13, (1.84666, 23.9)),
    (-39.582, 0.2, None),  # 20
    (-55.071, 4.18, (1.48749, 70.4)),
    (-41.535, 61.0, None),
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
