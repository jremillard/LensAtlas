"""US9042038B2/embodiment-1: telephoto lens, 16 elements, 391.976 mm, f/4.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 391.976 / 4.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (467.108, 10.0, (1.48749, 70.44)),  # 1
    (-467.108, 0.2, None),
    (90.944, 17.0, (1.497, 81.61)),
    (395.623, 23.311, None),
    (125.561, 2.54, (1.6968, 55.46)),  # 5
    (45.8, 19.0, (1.497, 81.61)),
    (0.0, 3.5, None),
    (-182.993, 3.0, (1.83481, 42.72)),
    (130.744, 3.918, None),
    (120.895, 5.0, (1.72825, 28.32)),  # 10
    (180.606, 1.0, None),
    (180.606, 11.0, (1.497, 81.61)),
    (-132.794, 11.75014, None),
    (0.0, 2.4, (1.48749, 70.44)),
    (88.416, 76.424019, None),  # 15
    (0.0, 2.0, None),  # 16: stop
    (106.016, 6.0, (1.70154, 41.15)),
    (-55.84, 1.5, (1.76182, 26.61)),
    (-711.3, 3.306, None),
    (121.063, 4.0, (1.84666, 23.78)),  # 20
    (-70.819, 1.0, (1.6779, 55.52)),
    (31.549, 4.5, None),
    (-53.211, 1.0, (1.6968, 55.46)),
    (185.513, 9.236, None),
    (66.705, 7.0, (1.58144, 40.89)),  # 25
    (-66.705, 3.504, None),
    (125.27, 9.5, (1.58144, 40.89)),
    (-38.741, 1.5, (1.84666, 23.78)),
    (-400.0, 72.910797, None),
    (0.0, 2.0, (1.5168, 64.2)),  # 30
    (0.0, 0.976265, None),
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
