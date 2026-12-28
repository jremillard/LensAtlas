"""US5920436A/example-1: camera lens, 9 elements, 24 mm, f/0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 24 / 0.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (268.23, 3.2, (1.785, 43.7)),  # 1
    (-95.04, 0.3, None),
    (26.75, 4.9, (1.835, 42.7)),
    (103.28, 0.46, None),
    (220.97, 1.25, (1.78472, 25.7)),  # 5
    (41.65, 0.1, None),
    (13.59, 3.25, (1.835, 42.7)),
    (18.12, 1.0, (1.64769, 33.9)),
    (9.29, 4.5, None),
    (0.0, 4.5, None),  # 10: stop
    (-11.37, 1.0, (1.84666, 23.9)),
    (53.35, 5.85, (1.883, 40.9)),
    (-17.18, 0.2, None),
    (70.44, 3.55, (1.883, 40.9)),
    (-35.35, 0.1, None),  # 15
    (23.33, 2.9, (1.835, 42.7)),
    (44.83, 10.0, None),
    (0.0, 2.65, (1.51633, 64.1)),
    (0.0, -1.5752, None),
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
