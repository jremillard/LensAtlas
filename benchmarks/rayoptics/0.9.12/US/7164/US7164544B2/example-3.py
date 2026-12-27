"""US7164544B2/example-3: telephoto lens, 15 elements, 294 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 294 / 4.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (0.0, 3.3, (1.586, 58.6)),  # 1
    (0.0, 0.15, None),
    (131.852, 8.56, (1.71943, 53)),
    (-346.555, 0.15, None),
    (72.296, 6.28, (1.60168, 61.3)),  # 5
    (148.006, 1.39, 1.70877),
    (244.534, 2.79, None),
    (-3838.833, 3.4, (1.86248, 27.4)),
    (106.486, 14.62, None),
    (50.572, 6.71, (1.54721, 51.1)),  # 10
    (143.866, 0.15, None),
    (51.21, 4.0, (1.85, 23)),
    (34.493, 10.79, None),
    (0.0, 1.67, None),  # 14: stop
    (74.863, 9.03, (1.64171, 32.5)),  # 15
    (-738.691, 2.0, (1.885, 41)),
    (54.049, 29.05, None),
    (179.692, 2.4, (1.85, 23)),
    (32.167, 6.33, (1.56211, 42.8)),
    (-46.491, 0.15, None),  # 20
    (390.958, 4.6, (1.85, 23)),
    (-30.396, 2.4, (1.81818, 46)),
    (37.035, 4.93, None),
    (-24.978, 2.4, (1.78, 50)),
    (-38.861, 7.69, None),  # 25
    (73.09, 7.16, (1.64039, 32.7)),
    (-32.869, 2.4, (1.85, 23)),
    (-73.397, 65.458899, None),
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
    sm.add_surface(
        [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
    )
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
