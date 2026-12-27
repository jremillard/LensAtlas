"""US7164544B2/example-2: telephoto lens, 15 elements, 294 mm, f/4.14. RayOptics 0.9.12.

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
    (145.785, 7.78, (1.66196, 56.7)),
    (-409.049, 1.26, 1.78927),
    (-225.467, 0.15, None),  # 5
    (79.549, 6.24, (1.63119, 59.2)),
    (189.549, 5.19, None),
    (-231.046, 3.4, (1.85, 23)),
    (205.144, 25.48, None),
    (83.098, 6.53, (1.60363, 40)),  # 10
    (-503.582, 0.15, None),
    (52.453, 4.0, (1.85, 23)),
    (35.937, 10.06, None),
    (0.0, 0.91, None),  # 14: stop
    (54.529, 4.69, (1.65301, 31.6)),  # 15
    (288.972, 2.0, (1.885, 41)),
    (42.732, 28.15, None),
    (123.421, 2.4, (1.85, 23)),
    (32.856, 7.01, (1.61831, 34.8)),
    (-57.494, 0.15, None),  # 20
    (181.625, 3.65, (1.77638, 25.2)),
    (-70.687, 2.4, (1.86287, 42.5)),
    (39.43, 5.3, None),
    (-29.062, 2.4, (1.53724, 65.6)),
    (-69.241, 3.31, None),  # 25
    (68.42, 6.07, (1.61596, 35)),
    (-47.67, 2.4, (1.885, 41)),
    (-112.533, 65.391128, None),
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
