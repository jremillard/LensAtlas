"""US9389400B2/example-2: camera lens, 23 elements, 51.492 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 51.492 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (147.14684, 2.312, (1.90366, 31.31)),  # 1
    (71.34579, 6.799, (1.497, 81.54)),
    (4466.14983, 0.262, None),
    (82.9206, 4.599, (1.45562, 91.31)),
    (222.61947, 0.209, None),  # 5
    (72.46651, 7.001, (1.48749, 70.24)),
    (2229.87611, 1.199, None),
    (83.14047, 6.305, (1.64769, 33.79)),
    (-54.99973, 1.501, (1.61772, 49.81)),
    (22.65737, 6.228, None),  # 10
    (-129.4671, 1.009, (1.53775, 74.7)),
    (23.4144, 5.501, (1.84661, 23.88)),
    (90.28797, 3.246, None),
    (-32.56444, 0.999, (1.91082, 35.25)),
    (-754.10763, 12.356, None),  # 15
    (-139.28102, 3.1, (1.91082, 35.25)),
    (-37.20322, 0.1, None),
    (45.57357, 5.511, (1.48749, 70.24)),
    (-45.00113, 1.1, (1.80518, 25.42)),
    (302.73331, 31.802, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (29.00638, 5.564, (1.53775, 74.7)),
    (-83.12098, 0.182, None),
    (28.22418, 2.499, (1.65412, 39.68)),
    (48.84185, 1.9, None),  # 25
    (-76.98887, 1.21, (1.90366, 31.31)),
    (20.91613, 7.501, (1.53775, 74.7)),
    (-71.39743, 3.663, None),
    (101.15891, 4.706, (1.80518, 25.42)),
    (-24.63022, 0.882, (1.603, 65.44)),  # 30
    (26.11599, 3.199, None),
    (-41.5953, 0.899, (1.801, 34.97)),
    (49.70954, 2.255, None),
    (43.72156, 5.6, (1.8, 29.84)),
    (-36.00246, 2.992, None),  # 35
    (36.16338, 5.708, (1.48749, 70.24)),
    (-25.22381, 1.199, (1.80518, 25.42)),
    (-148.78795, 4.102, None),
    (-27.60609, 1.199, (1.91082, 35.25)),
    (-43.25152, 23.562, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 1.997037, None),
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
