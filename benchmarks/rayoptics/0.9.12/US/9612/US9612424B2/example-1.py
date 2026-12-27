"""US9612424B2/example-1: camera lens, 16 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.170228, 0.3735, (1.883, 40.76)),  # 1
    (-17.160465, 0.098, (1.497, 81.54)),
    (0.931126, 0.4842, None),
    (2.0101, 0.062, (1.883, 40.76)),
    (0.974087, 0.3763, None),  # 5
    (-1.064022, 0.0528, (1.80809, 22.76)),
    (1.745139, 0.305, (1.51633, 64.14)),
    (-1.745139, 0.008, None),
    (0.0, 0.2221, (1.85026, 32.27)),
    (-1.592579, 0.0076, None),  # 10
    (1.901365, 0.1969, (1.84666, 23.88)),
    (45.633058, 0.2443, None),
    (39.318248, 0.1763, (1.755, 52.32)),
    (-1.361496, 0.048, (1.51742, 52.43)),
    (1.857037, 0.3951, None),  # 15
    (0.0, 0.2546, None),  # 16: stop
    (14.626601, 0.056, (1.83481, 42.73)),
    (1.137681, 0.2174, (1.497, 81.54)),
    (-1.847704, 0.0688, None),
    (-0.869676, 0.048, (1.51742, 52.43)),  # 20
    (-1.435003, 0.0287, None),
    (-5.516513, 0.2774, (1.497, 81.54)),
    (-0.736632, 0.0512, (1.84666, 23.88)),
    (-1.332339, 0.008, None),
    (-5.128717, 0.3584, (1.64, 60.08)),  # 25
    (-1.487628, 0.008, None),
    (5.773, 0.1781, (1.83481, 42.73)),
    (-5.773, 0.2001, None),
    (0.0, 0.092, (1.51633, 64.14)),
    (0.0, 1.1183, None),  # 30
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
