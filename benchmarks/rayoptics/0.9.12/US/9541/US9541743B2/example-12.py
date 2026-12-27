"""US9541743B2/example-12: camera lens, 13 elements, 10 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 10 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.1839, 2.134, (1.72342, 37.95)),  # 1
    (-103.2523, 1.602, None),
    (39.3346, 1.146, (1.7432, 49.34)),
    (11.4922, 1.994, None),
    (-17.9482, 0.562, (1.80518, 25.42)),  # 5
    (18.8292, 8.295, None),
    (-135.151, 1.748, (1.80518, 25.42)),
    (-22.8628, 13.972, None),
    (33.8765, 1.146, (1.63854, 55.38)),
    (-73.284, 7.509, None),  # 10
    (0.0, 9.716, None),  # 11: stop
    (1050.3377, 2.191, (1.58913, 61.14)),
    (-10.9223, 0.859, (1.834, 37.16)),
    (-16.965, 0.572, None),
    (18.8345, 0.652, (1.48749, 70.23)),  # 15
    (18.9037, 0.405, (1.58144, 40.75)),
    (10.2656, 1.735, None),
    (-8.1473, 0.862, (1.804, 46.58)),
    (17.1499, 3.023, (1.497, 81.54)),
    (-13.3324, 0.0, None),  # 20
    (46.1892, 2.546, (1.497, 81.54)),
    (-10.8541, 0.344, None),
    (16.467, 2.906, (1.497, 81.54)),
    (-1073.5805, 5.17, None),
    (0.0, 20.047, (1.51633, 64.14)),  # 25
    (0.0, 0.859, (1.50847, 61.19)),
    (0.0, 0.002286, None),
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
