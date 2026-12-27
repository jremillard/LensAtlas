"""US10620398B2/example-3: telephoto lens, 18 elements, 122.19 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 122.19 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (315.10115, 3.57, (1.6398, 34.47)),  # 1
    (-269.45621, 0.5, None),
    (245.50553, 3.239, (1.603, 65.44)),
    (-71798.38632, 0.277, None),
    (80.33138, 3.953, (1.43875, 94.66)),  # 5
    (378.85126, 0.136, None),
    (103.57496, 4.191, (1.762, 40.1)),
    (-318.22221, 1.4, (2.001, 29.13)),
    (209.0925, 4.607, None),
    (-387.29643, 1.315, (1.48749, 70.24)),  # 10
    (47.51785, 32.238, None),
    (0.0, 31.338, None),  # 12: stop
    (41.12143, 4.044, (1.43875, 94.66)),
    (-182.22016, 0.1, None),
    (52.0866, 1.01, (1.7495, 35.33)),  # 15
    (20.25909, 5.014, (1.59522, 67.73)),
    (207.52431, 2.497, None),
    (480.50586, 1.0, (1.84666, 23.78)),
    (29.80267, 2.447, None),
    (41.22579, 3.401, (1.6968, 55.53)),  # 20
    (-196.40356, 3.0, None),
    (253.47108, 0.96, (1.755, 52.32)),
    (17.54862, 2.8, (2.001, 29.13)),
    (25.95615, 3.2, None),
    (-85.0, 1.5, (1.62041, 60.29)),  # 25
    (165.0, 4.654, None),
    (-59.14254, 0.928, (1.59522, 67.73)),
    (63.75044, 4.5, (2.00069, 25.46)),
    (-62.32024, 3.404, None),
    (39.71653, 6.5, (1.6968, 55.53)),  # 30
    (-59.22904, 4.0, None),
    (-52.74432, 1.25, (2.001, 29.13)),
    (399.0, 28.403, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 35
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
