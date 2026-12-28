"""US4029397A/embodiment-2: camera lens, 12 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (569.68, 18.66, (1.834, 37.19)),  # 1
    (1312.9, 1.1, None),
    (172.2, 8.78, (1.67, 57.33)),
    (69.51, 26.89, None),
    (178.55, 8.67, (1.67, 57.33)),  # 5
    (99.74, 23.27, None),
    (426.56, 23.33, (1.804, 46.57)),
    (-2013.62, 1.1, None),
    (106.36, 5.49, (1.6968, 55.62)),
    (56.06, 9.93, None),  # 10
    (149.21, 5.49, (1.6968, 55.62)),
    (52.82, 45.39, (1.5927, 35.24)),
    (2175.7, 7.745, None),
    (0.0, 7.745, None),  # 14: stop
    (873.97, 32.93, (1.64, 60.25)),  # 15
    (-75.3, 5.49, (1.51454, 54.69)),
    (-108.45, 12.07, None),
    (-186.6, 5.49, (1.80518, 25.43)),
    (229.47, 5.49, None),
    (-5246.59, 13.72, (1.618, 63.38)),  # 20
    (-98.06, 0.82, None),
    (-260.05, 12.35, (1.618, 63.38)),
    (-109.93, 216.5048, None),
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
