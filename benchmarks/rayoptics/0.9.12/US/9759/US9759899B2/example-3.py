"""US9759899B2/example-3: camera lens, 17 elements, 8.182 mm, f/1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 8.182 / 1.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (63.66603, 1.6, (2.001, 25.46)),  # 1
    (44.02708, 8.5455, (1.595, 67.73)),
    (-366.6782, 0.01, None),
    (41.66604, 5.5001, (1.497, 81.61)),
    (128.13582, 0.885, None),  # 5
    (0.0, 0.8, (2.001, 29.13)),
    (16.70874, 4.0043, None),
    (-60.43157, 0.81, (1.613, 44.27)),
    (18.98652, 4.1364, (2.104, 17.02)),
    (-601.85497, 0.7505, None),  # 10
    (-56.29797, 0.7501, (2.104, 17.02)),
    (0.0, 32.664, None),
    (-24.42216, 0.7598, (1.541, 47.2)),
    (41.35198, 1.5777, (2.003, 19.32)),
    (81.97129, 5.51, None),  # 15
    (-81.03389, 3.0109, (1.9, 37.37)),
    (-22.38757, 1.0, None),
    (0.0, 2.5, None),  # 18: stop
    (25.00013, 2.8689, (1.497, 81.61)),
    (110.9665, 0.1, None),  # 20
    (18.38614, 5.0002, (1.538, 74.7)),
    (-75.37886, 0.9622, None),
    (-26.86358, 1.0, (1.923, 18.9)),
    (86.79343, 7.5002, None),
    (-141.35753, 3.0323, (2.003, 19.32)),  # 25
    (-23.67975, 0.1, None),
    (0.0, 1.0, (1.752, 25.05)),
    (13.88882, 2.3808, None),
    (43.61778, 2.5001, (1.697, 55.53)),
    (-43.61847, 0.1, None),  # 30
    (17.91587, 2.8817, (1.497, 81.61)),
    (0.0, 0.0, None),
    (0.0, 4.0, (1.516, 64.05)),
    (0.0, 10.051874, None),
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
