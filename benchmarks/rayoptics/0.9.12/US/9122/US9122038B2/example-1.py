"""US9122038B2/example-1: camera lens, 13 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.45973, 0.17797, (1.7725, 49.6)),  # 1
    (0.0, 0.01285, None),
    (1.45911, 0.0534, (1.48749, 70.23)),
    (0.67242, 0.31686, None),
    (-2.05344, 0.04272, (1.48749, 70.23)),  # 5
    (1.1273, 0.0493, None),
    (2.08154, 0.04201, (1.497, 81.54)),
    (0.86093, 0.23362, None),
    (1.39206, 0.22035, (1.71299, 53.87)),
    (-1.49344, 0.04043, (1.59551, 39.24)),  # 10
    (-3.39189, 0.01142, None),
    (1.29707, 0.51398, (1.71299, 53.87)),
    (-0.84547, 0.03881, (1.60342, 38.03)),
    (0.91039, 0.17561, None),
    (0.0, 0.34041, None),  # 15: stop
    (0.0, 0.0257, None),
    (-3.29669, 0.07819, (1.71299, 53.87)),
    (-1.09596, 0.05247, None),
    (-0.57148, 0.03616, (1.58144, 40.75)),
    (2.07628, 0.25556, (1.497, 81.54)),  # 20
    (-0.70628, 0.00714, None),
    (-10.54116, 0.07419, (1.59522, 67.74)),
    (-2.36613, 0.00714, None),
    (1.54967, 0.14214, (1.62041, 60.29)),
    (-7.75941, 0.91259, None),  # 25
    (0.0, 0.10851, (1.5168, 64.2)),
    (0.0, 0.05714, None),
]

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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
