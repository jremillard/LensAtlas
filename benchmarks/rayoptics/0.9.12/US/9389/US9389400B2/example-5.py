"""US9389400B2/example-5: camera lens, 23 elements, 51.515 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 51.515 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (308.24145, 2.39, (1.801, 34.97)),  # 1
    (78.18266, 7.85, (1.497, 81.54)),
    (-340.82791, 0.2, None),
    (66.71039, 6.6, (1.43875, 94.94)),
    (720.82813, 0.2, None),  # 5
    (71.57189, 4.95, (1.497, 81.54)),
    (271.9872, 1.199, None),
    (100.51474, 5.71, (1.72047, 34.71)),
    (-47.31525, 1.55, (1.6223, 53.17)),
    (25.05895, 5.799, None),  # 10
    (-81.14905, 1.26, (1.497, 81.54)),
    (26.42066, 5.385, (1.84661, 23.88)),
    (110.30764, 3.945, None),
    (-30.83422, 1.25, (1.91082, 35.25)),
    (339.66055, 14.144, None),  # 15
    (-578.30556, 2.95, (1.801, 34.97)),
    (-44.53935, 0.1, None),
    (76.28815, 4.31, (1.618, 63.33)),
    (-43.38154, 1.15, (1.80518, 25.42)),
    (0.0, 27.855, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (27.81766, 6.849, (1.497, 81.54)),
    (-58.16078, 0.15, None),
    (34.51417, 2.55, (1.65412, 39.68)),
    (107.98255, 1.61, None),  # 25
    (-54.74993, 1.21, (1.90366, 31.31)),
    (23.44507, 5.499, (1.497, 81.54)),
    (-83.55949, 2.5, None),
    (343.99918, 3.771, (1.80518, 25.42)),
    (-24.56535, 0.95, (1.58913, 61.13)),  # 30
    (39.79185, 2.559, None),
    (-45.16452, 1.05, (1.801, 34.97)),
    (60.11939, 4.533, None),
    (51.91667, 6.541, (1.8, 29.84)),
    (-39.70261, 4.0, None),  # 35
    (54.95096, 6.95, (1.48749, 70.24)),
    (-27.73386, 1.31, (1.80518, 25.42)),
    (-89.67633, 3.413, None),
    (-27.1578, 1.31, (1.91082, 35.25)),
    (-45.53256, 24.577, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 1.998324, None),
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
