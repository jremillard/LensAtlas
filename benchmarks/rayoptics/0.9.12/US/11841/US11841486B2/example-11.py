"""US11841486B2/example-11: telephoto lens, 17 elements, 79.213 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 79.213 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-386.94657, 1.8, (1.6968, 55.53)),  # 1
    (119.46581, 2.5, None),
    (207.26394, 4.0, (1.95375, 32.32)),
    (-238.96341, 0.1, None),
    (76.64894, 4.5, (1.59522, 67.73)),  # 5
    (248.42469, 0.1, None),
    (63.92071, 5.5, (1.43875, 94.66)),
    (216.59149, 0.1, None),
    (107.16236, 1.5, (1.85025, 30.05)),
    (85.24799, 7.998, (1.65412, 39.68)),  # 10
    (-205.11243, 1.0, None),
    (-197.70982, 1.5, (1.92119, 23.96)),
    (90.62875, 4.51, (1.4586, 90.19)),
    (-30275.61759, 8.13, None),
    (0.0, 5.043, None),  # 15: stop
    (-43.4942, 1.0, (1.8919, 37.13)),
    (185.12129, 6.01, (1.7725, 49.6)),
    (-44.59399, 0.6, None),
    (-428.71303, 4.0, (2.1042, 17.02)),
    (-76.0592, 1.5, (1.58144, 40.75)),  # 20
    (37.0098, 14.864, None),
    (36.00466, 5.851, (1.59522, 67.73)),
    (-124.44012, 0.1, None),
    (829.97224, 5.14, (1.90043, 37.37)),
    (-51.93826, 1.36, (1.6727, 32.1)),  # 25
    (28.1082, 3.3, None),
    (34.48127, 9.174, (1.7725, 49.6)),
    (-110.39811, 2.231, None),
    (-38.11168, 1.35, (1.48749, 70.44)),
    (89.57871, 21.429, None),  # 30
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
