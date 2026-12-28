"""US4793698A/example-1: telephoto lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.757, 4.323, (1.48749, 70.1)),  # 1
    (641.659, 0.13, None),
    (32.35, 4.475, (1.58913, 61)),
    (74.003, 0.13, None),
    (22.613, 4.651, (1.713, 53.8)),  # 5
    (40.543, 2.077, None),
    (41.889, 1.527, (1.76182, 27.5)),
    (15.566, 5.247, None),
    (0.0, 2.0, None),  # 9: stop
    (66.442, 1.527, (1.7725, 49.6)),  # 10
    (20.897, 2.329, (1.74077, 27.8)),
    (30.363, 10.753, None),
    (-68.557, 1.527, (1.51633, 64.1)),
    (-183.222, 14.075, None),
    (45.135, 4.055, (1.53172, 48.9)),  # 15
    (-240.88, 34.3594, None),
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
