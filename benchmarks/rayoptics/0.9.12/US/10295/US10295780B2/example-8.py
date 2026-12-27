"""US10295780B2/example-8: camera lens, 14 elements, 61.73 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 61.73 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (325.1574, 5.0, (1.72916, 54.68)),  # 1
    (-79.074, 0.1, None),
    (42.681, 3.64, (1.788, 47.37)),
    (724.664, 1.08, None),
    (-125.9666, 1.1, (1.71736, 29.52)),  # 5
    (21.1617, 1.04, None),
    (22.3897, 3.9, (1.8515, 40.78)),
    (214.9291, 0.87, None),
    (-440.056, 0.92, (1.6727, 32.1)),
    (20.8243, 2.8, None),  # 10
    (-77.9317, 0.87, (1.69895, 30.13)),
    (22.8389, 3.58, (2.00272, 19.32)),
    (7632.2477, 17.09, None),
    (0.0, 14.7, None),  # 14: stop
    (239.546, 3.57, (1.497, 81.54)),  # 15
    (-34.009, 0.3, None),
    (36.7864, 4.99, (1.6968, 55.53)),
    (-32.1878, 2.34, (1.92286, 18.9)),
    (-121.7957, 1.97, None),
    (-139.3993, 4.0, (1.92119, 23.96)),  # 20
    (-21.7994, 0.96, (1.83481, 42.72)),
    (22.9173, 4.0, None),
    (73.5605, 1.8, (1.5168, 64.2)),
    (66.0768, 0.41, None),
    (28.1795, 4.0, (1.755, 52.32)),  # 25
    (87.0844, 25.64, None),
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
