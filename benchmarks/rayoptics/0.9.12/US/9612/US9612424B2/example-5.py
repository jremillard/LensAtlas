"""US9612424B2/example-5: camera lens, 16 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.087415, 0.3822, (1.7859, 44.2)),  # 1
    (-13.798931, 0.0982, (1.497, 81.54)),
    (0.895368, 0.4849, None),
    (2.305932, 0.0621, (1.618, 63.33)),
    (1.080545, 0.3417, None),  # 5
    (-1.220676, 0.0529, (1.80809, 22.76)),
    (2.121321, 0.2475, (1.43875, 94.93)),
    (-5.492339, 0.0576, None),
    (31.366299, 0.2415, (1.834, 37.16)),
    (-1.623877, 0.0076, None),  # 10
    (2.332739, 0.1894, (1.84139, 24.56)),
    (-14.947386, 0.4702, None),
    (1.477198, 0.2396, (1.618, 63.33)),
    (-1.358832, 0.0481, (1.51742, 52.43)),
    (0.938717, 0.2278, None),  # 15
    (0.0, 0.2585, None),  # 16: stop
    (-8.497068, 0.0561, (1.83481, 42.73)),
    (1.110325, 0.2213, (1.618, 63.33)),
    (-1.660461, 0.077, None),
    (-0.757333, 0.0481, (1.58267, 46.42)),  # 20
    (-1.429189, 0.0262, None),
    (-20.557595, 0.3195, (1.497, 81.54)),
    (-0.76856, 0.0513, (1.84666, 23.78)),
    (-1.294897, 0.008, None),
    (-3.439448, 0.2103, (1.64, 60.08)),  # 25
    (-1.282361, 0.008, None),
    (6.069758, 0.1656, (1.834, 37.16)),
    (-6.069758, 0.2004, None),
    (0.0, 0.0922, (1.51633, 64.14)),
    (0.0, 1.1234, None),  # 30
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
