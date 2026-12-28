"""US20120063011A1/example-1: camera lens, 11 elements, 50.688 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 50.688 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.666, 9.2, (1.83481, 42.7)),  # 1
    (26.888, 6.47, None),
    (85.626, 6.5, (1.84666, 23.9)),
    (26.887, 8.32, None),
    (97.855, 9.89, (1.883, 40.8)),  # 5
    (-45.984, 10.02, (1.48749, 70.2)),
    (33.114, 9.55, (1.83481, 42.7)),
    (73.76, 1.85, None),
    (-47.229, 4.89, (1.62041, 60.3)),
    (-28.844, 6.75, None),  # 10
    (0.0, 7.64, None),  # 11: stop
    (33.067, 3.04, (1.84666, 23.9)),
    (47.032, 7.21, None),
    (-175.66, 1.3, (1.8, 29.8)),
    (29.231, 12.75, (1.497, 81.5)),  # 15
    (-19.077, 1.63, (1.70154, 41.2)),
    (-43.882, 0.2, None),
    (-144.9, 4.35, (1.83481, 42.7)),
    (-46.43, 61.835, None),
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
