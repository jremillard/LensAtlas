"""US7164544B2/example-5: telephoto lens, 15 elements, 294 mm, f/4.14. RayOptics 0.9.12.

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
    (112.548, 9.52, (1.55843, 64)),
    (-335.76, 0.15, None),
    (61.421, 5.87, (1.62227, 60.1)),  # 5
    (95.489, 4.57, 1.6959),
    (499.7, 0.92, None),
    (1587.38, 3.4, (1.85, 23)),
    (45.822, 4.14, None),
    (44.645, 8.35, (1.7118, 51)),  # 10
    (118.575, 4.51, None),
    (34.739, 4.81, (1.62, 60.3)),
    (28.293, 21.32, None),
    (0.0, 2.63, None),  # 14: stop
    (93.808, 4.14, (1.7186, 27.5)),  # 15
    (-126.099, 2.0, (1.885, 41)),
    (51.473, 20.82, None),
    (87.907, 2.4, (1.85, 23)),
    (31.11, 7.22, (1.59105, 38.1)),
    (-47.939, 0.15, None),  # 20
    (175.369, 4.58, (1.84876, 23)),
    (-38.666, 2.4, (1.885, 41)),
    (31.994, 5.72, None),
    (-24.511, 2.4, (1.78, 50)),
    (-39.09, 3.79, None),  # 25
    (60.515, 7.83, (1.61268, 35.4)),
    (-29.65, 2.4, (1.85, 23)),
    (-66.516, 65.623624, None),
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
