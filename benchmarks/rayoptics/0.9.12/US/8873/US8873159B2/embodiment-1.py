"""US8873159B2/embodiment-1: camera lens, 10 elements, 51.89 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 51.89 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (209.731, 5.49, (1.7725, 49.6)),  # 1
    (-116.465, 0.33, None),
    (43.335, 4.34, (1.7725, 49.6)),
    (96.839, 3.82, None),
    (-88.655, 1.7, (1.74077, 27.8)),  # 5
    (24.344, 0.14, None),
    (24.771, 7.88, (1.883, 40.8)),
    (-153.225, 2.0, None),
    (301.299, 4.42, (1.84666, 23.8)),
    (-31.575, 1.2, (1.83481, 42.7)),  # 10
    (31.575, 11.309, None),
    (0.0, 3.42, None),  # 12: stop
    (-26.829, 4.0, (1.76182, 26.6)),
    (24.609, 5.9, (1.883, 40.8)),
    (-33.219, 2.98, None),  # 15
    (43.349, 4.72, (1.883, 40.8)),
    (-76.762, 1.45, None),
    (-34.953, 1.4, (1.56732, 42.8)),
    (-2722.121, 19.18, None),
    (0.0, 2.8, (1.5168, 64.2)),  # 20
    (0.0, 0.5, None),
    (0.0, 0.004792, None),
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
