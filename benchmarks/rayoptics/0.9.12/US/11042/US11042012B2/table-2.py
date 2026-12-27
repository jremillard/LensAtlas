"""US11042012B2/table-2: telephoto lens, 18 elements, 490 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 490 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (246.184, 9.84, (1.59349, 67)),  # 1
    (7777.408, 144.07, None),
    (90.915, 12.21, (1.437, 95.1)),
    (-527.016, 0.0, None),
    (-527.016, 1.85, (1.8061, 33.3)),  # 5
    (112.626, 0.14, None),
    (80.019, 8.3, (1.437, 95.1)),
    (289.154, 26.22, None),
    (73.539, 3.98, (1.92286, 18.9)),
    (116.802, 0.15, None),  # 10
    (84.384, 2.1, (1.83481, 42.7)),
    (39.915, 11.42, (1.437, 95.1)),
    (217.108, 6.41, None),
    (0.0, 3.77, None),  # 14: stop
    (449.487, 1.6, (1.59522, 67.7)),  # 15
    (69.954, 46.69, None),
    (200.917, 1.3, (1.89286, 20.4)),
    (38.569, 4.77, (1.8061, 33.3)),
    (-622.316, 1.03, None),
    (86.674, 4.54, (1.6668, 33)),  # 20
    (-56.951, 1.3, (1.59522, 67.7)),
    (48.644, 2.97, None),
    (-148.46, 1.1, (1.7725, 49.6)),
    (72.673, 4.75, None),
    (68.402, 3.23, (1.76182, 26.5)),  # 25
    (-451.612, 44.09, None),
    (54.085, 4.62, (1.66565, 35.6)),
    (359.236, 1.6, (1.92286, 20.9)),
    (86.966, 17.75, None),
    (-68.784, 1.6, (1.72916, 54.7)),  # 30
    (238.667, 1.0, None),
    (206.217, 4.27, (1.58144, 40.8)),
    (-83.915, 33.39, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
