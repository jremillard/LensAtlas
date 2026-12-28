"""US4487485A/example-1: camera lens, 9 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (391.289, 7.04, (1.58913, 61)),  # 1
    (5866.233, 0.22, None),
    (71.556, 3.33, (1.48749, 70.1)),
    (38.809, 17.11, None),
    (144.444, 2.89, (1.48749, 70.1)),  # 5
    (47.511, 23.13, None),
    (126.869, 34.47, (1.72, 43.7)),
    (-30309.433, 3.889, None),
    (0.0, 3.891, None),  # 9: stop
    (270, 23.67, (1.72, 43.7)),  # 10
    (-91.867, 4.33, None),
    (-174.198, 11.89, (1.80518, 25.4)),
    (118.222, 6.18, None),
    (-169.133, 5.56, (1.83481, 42.7)),
    (-82, 0.22, None),  # 15
    (-2966.666, 2.67, (1.80518, 25.4)),
    (208, 9.04, (1.804, 46.6)),
    (-152.087, 137.8, None),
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
