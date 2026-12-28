"""US4770511A/embodiment-2: camera lens, 17 elements, 36.16 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 36.16 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (158.96, 1.5, (1.80518, 25.36)),  # 1
    (64.18, 8.0, (1.49782, 82.28)),
    (-138.79, 0.1, None),
    (47.22, 4.3, (1.67003, 47.05)),
    (127.19, 1.266, None),  # 5
    (133.06, 1.3, (1.90265, 35.76)),
    (23.64, 2.9, None),
    (154.62, 4.2, (1.80518, 25.36)),
    (-32.48, 1.1, (1.80411, 46.43)),
    (117.17, 2.7, None),  # 10
    (-25.41, 1.0, (1.713, 53.97)),
    (30.77, 2.8, (1.86074, 23)),
    (483.93, 19.17, None),
    (0.0, 0.897, None),  # 14: stop
    (-486.79, 2.5, (1.5168, 64.12)),  # 15
    (-39.43, 0.1, None),
    (36.24, 4.5, (1.5186, 70.08)),
    (-84.69, 0.8, None),
    (-47.65, 1.0, (1.86074, 23)),
    (-121.84, 17.344, None),  # 20
    (72.48, 3.0, (1.5168, 64.12)),
    (-115.65, 0.1, None),
    (46.78, 3.9, (1.62041, 60.29)),
    (107.74, 7.0, None),
    (-89.69, 2.0, (1.79631, 40.98)),  # 25
    (37.59, 2.5, None),
    (-289.15, 2.5, (1.5168, 64.12)),
    (-47.37, 0.1, None),
    (93.53, 6.5, (1.51835, 60.34)),
    (-24.61, 1.3, (1.78797, 47.53)),  # 30
    (-43.43, 54.3714, None),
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
