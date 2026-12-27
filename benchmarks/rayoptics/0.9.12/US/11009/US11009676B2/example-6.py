"""US11009676B2/example-6: telephoto lens, 11 elements, 73.508 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 73.508 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.13544, 2.16, (1.5168, 64.2)),  # 1
    (179.04208, 0.2, None),
    (46.96191, 3.104, (1.48749, 70.24)),
    (150.89626, 8.667, None),
    (23.89978, 5.74, (1.59522, 67.73)),  # 5
    (-63.16465, 0.8, (1.5168, 64.2)),
    (16.22957, 4.21, None),
    (0.0, 10.457, None),  # 8: stop
    (-18.84784, 0.81, (1.54814, 45.78)),
    (27.45218, 6.814, (1.59522, 67.73)),  # 10
    (-28.03959, 0.2, None),
    (-500.88226, 3.064, (1.48749, 70.24)),
    (-53.29564, 6.011, None),
    (-606.8346, 3.069, (1.48749, 70.24)),
    (-54.36419, 1.806, None),  # 15
    (-274.92257, 5.047, (1.84666, 23.78)),
    (36.72507, 7.24, None),
    (39.45725, 5.512, (1.76182, 26.52)),
    (-64.14717, 12.15, None),
    (-33.51306, 1.0, (1.60342, 38.03)),  # 20
    (2655633.20542, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.338, None),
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
