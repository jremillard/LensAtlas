"""US9638891B2/example-11: camera lens, 8 elements, 16.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.01 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.99034, 2.889, (1.51633, 64.14)),  # 1
    (-70.40163, 0.1, None),
    (9.10129, 2.887, (1.48749, 70.24)),
    (5.57591, 4.987, None),
    (-7.86608, 1.641, (1.52249, 59.83)),  # 5
    (16.37244, 0.684, None),
    (-39.08281, 2.149, (1.7725, 49.6)),
    (-11.27359, 1.5, None),
    (0.0, 2.039, None),  # 9: stop
    (-169.96861, 3.168, (1.618, 63.33)),  # 10
    (-7.29744, 3.556, (1.84666, 23.78)),
    (-10.95722, 0.1, None),
    (17.59721, 0.989, (1.72825, 28.46)),
    (10.45205, 3.045, (1.48749, 70.24)),
    (-93.42985, 5.0, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 10.794, None),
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
