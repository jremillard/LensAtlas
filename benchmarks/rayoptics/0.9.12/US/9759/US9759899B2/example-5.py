"""US9759899B2/example-5: camera lens, 17 elements, 8.206 mm, f/1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 8.206 / 1.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.48071, 1.6, (2.001, 25.46)),  # 1
    (44.43341, 8.4768, (1.595, 67.73)),
    (-367.32079, 0.01, None),
    (41.66625, 5.5141, (1.497, 81.61)),
    (129.40447, 0.867, None),  # 5
    (0.0, 0.8, (2.001, 29.13)),
    (16.69774, 3.9867, None),
    (-70.05994, 0.81, (1.613, 44.27)),
    (18.36168, 4.3458, (2.104, 17.02)),
    (-320.36402, 0.6421, None),  # 10
    (-60.9144, 0.7501, (2.104, 17.02)),
    (210.36913, 32.956, None),
    (-24.57051, 0.7598, (1.541, 47.2)),
    (55.46947, 1.472, (2.003, 19.32)),
    (125.32931, 5.636, None),  # 15
    (-104.2431, 3.0346, (1.9, 37.37)),
    (-23.40188, 1.0, None),
    (0.0, 2.5, None),  # 18: stop
    (24.99978, 2.7132, (1.497, 81.61)),
    (86.90996, 0.1, None),  # 20
    (19.21931, 5.0002, (1.538, 74.7)),
    (-64.98833, 0.9639, None),
    (-25.83592, 1.0, (1.923, 18.9)),
    (120.45343, 7.5001, None),
    (-107.59119, 2.9425, (2.003, 19.32)),  # 25
    (-23.20531, 0.1, None),
    (0.0, 1.0, (1.752, 25.05)),
    (13.88882, 2.5001, None),
    (43.17006, 2.4998, (1.697, 55.53)),
    (-43.17006, 0.1, None),  # 30
    (17.79155, 2.5307, (1.497, 81.61)),
    (0.0, 0.0, None),
    (0.0, 4.0, (1.516, 64.05)),
    (0.0, 10.002034, None),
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
