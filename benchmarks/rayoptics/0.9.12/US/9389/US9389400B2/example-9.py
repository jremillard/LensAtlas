"""US9389400B2/example-9: camera lens, 23 elements, 51.526 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 51.526 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (257.91881, 2.39, (1.834, 37.16)),  # 1
    (73.18612, 7.85, (1.497, 81.54)),
    (-329.42308, 0.2, None),
    (62.30117, 6.6, (1.437, 95.1)),
    (849.43043, 0.2, None),  # 5
    (72.8723, 4.95, (1.497, 81.54)),
    (263.7854, 1.199, None),
    (107.78333, 5.71, (1.72047, 34.71)),
    (-47.76821, 1.55, (1.6223, 53.17)),
    (25.18309, 5.631, None),  # 10
    (-93.23488, 1.26, (1.497, 81.54)),
    (26.34063, 3.999, (1.84661, 23.88)),
    (99.67576, 4.0, None),
    (-31.0964, 1.25, (1.91082, 35.25)),
    (318.83279, 14.542, None),  # 15
    (-974.57258, 2.95, (1.801, 34.97)),
    (-43.76266, 0.1, None),
    (65.14269, 4.31, (1.53775, 74.7)),
    (-49.97731, 1.15, (1.80518, 25.42)),
    (0.0, 26.846, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (28.69392, 7.001, (1.497, 81.54)),
    (-59.87797, 0.15, None),
    (34.0959, 2.55, (1.65412, 39.68)),
    (85.63948, 1.61, None),  # 25
    (-54.93056, 1.21, (1.90366, 31.31)),
    (24.95033, 6.359, (1.497, 81.54)),
    (-76.31225, 2.5, None),
    (141.63653, 3.771, (1.80518, 25.42)),
    (-23.83965, 0.95, (1.58913, 61.13)),  # 30
    (30.73799, 2.499, None),
    (-37.50492, 1.05, (1.801, 34.97)),
    (53.05759, 2.617, None),
    (55.65453, 6.802, (1.834, 37.16)),
    (-41.09507, 4.001, None),  # 35
    (52.54294, 6.611, (1.48749, 70.24)),
    (-38.16059, 1.31, (1.80518, 25.42)),
    (-57.00236, 3.27, None),
    (-28.1903, 1.31, (1.91082, 35.25)),
    (-47.93144, 28.451, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.004152, None),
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
