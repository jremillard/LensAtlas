"""US5490014A/embodiment-1: camera lens, 12 elements, 195 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 195 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (148.75, 11.5, (1.49782, 82.6)),  # 1
    (-1205.785, 0.3, None),
    (142.017, 14.5, (1.49782, 82.6)),
    (-320.577, 2.0, None),
    (-307.636, 3.7, (1.7495, 35.2)),  # 5
    (280.469, 1.0, None),
    (136.923, 8.0, (1.49782, 82.6)),
    (348.636, 30.9, None),
    (121.116, 3.9, (1.64, 60)),
    (41.001, 15.0, (1.59319, 67.9)),  # 10
    (178.431, 5.9982, None),
    (-1353.905, 6.0, (1.84666, 23.8)),
    (-105.258, 3.0, (1.5168, 64.1)),
    (76.392, 7.1, None),
    (-104.451, 3.5, (1.4645, 65.7)),  # 15
    (61.871, 22.7762, None),
    (1692.861, 7.5, (1.6935, 53.7)),  # 17: stop
    (-47.031, 2.5, (1.74, 28.2)),
    (-306.591, 0.3, None),
    (129.809, 6.0, (1.77279, 49.4)),  # 20
    (-165.858, 78.9864, None),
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
