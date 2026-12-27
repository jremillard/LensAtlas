"""US9857573B2/example-4: telephoto lens, 21 elements, 102.916 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 102.916 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (261.69144, 2.22, (1.83481, 42.72)),  # 1
    (107.0388, 9.0, (1.497, 81.54)),
    (-1029.68373, 0.15, None),
    (97.17921, 8.7, (1.43875, 94.94)),
    (-32440.75797, 47.161, None),  # 5
    (-405.23012, 3.939, (1.59551, 39.24)),
    (-46.61633, 1.0, (1.72916, 54.68)),
    (-99.92995, 2.8, None),
    (-613.5632, 1.01, (1.59522, 67.73)),
    (29.81511, 3.0, (1.84666, 23.78)),  # 10
    (46.91136, 3.549, None),
    (-71.42841, 1.0, (1.83481, 42.72)),
    (173.10115, 32.187, None),
    (81.36754, 5.121, (1.64, 60.08)),
    (-58.05855, 0.15, None),  # 15
    (35.63695, 7.01, (1.497, 81.54)),
    (-44.63558, 1.0, (1.91082, 35.25)),
    (146.58133, 2.0, None),
    (43.19398, 7.01, (1.6398, 34.47)),
    (-24.82487, 1.0, (1.59551, 39.24)),  # 20
    (25.47397, 2.681, None),
    (0.0, 10.237, None),  # 22: stop
    (53.92651, 5.0, (1.497, 81.54)),
    (-78.38535, 0.803, None),
    (-33.76811, 1.0, (1.60562, 43.71)),  # 25
    (-100.32701, 1.5, None),
    (43.03999, 1.01, (1.801, 34.97)),
    (22.43546, 5.0, (1.51742, 52.43)),
    (-39.11154, 7.014, None),
    (117.6856, 1.0, (1.618, 63.33)),  # 30
    (17.30264, 2.5, None),
    (-156.38439, 1.01, (1.497, 81.54)),
    (15.76729, 4.276, (1.66672, 48.32)),
    (104.6841, 4.801, None),
    (660.95421, 3.0, (1.51742, 52.43)),  # 35
    (-79.06941, 34.73, None),
    (0.0, 2.15, (1.54763, 54.99)),
    (0.0, 0.7, (1.49784, 54.95)),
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
