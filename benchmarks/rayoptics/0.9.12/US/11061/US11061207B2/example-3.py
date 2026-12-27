"""US11061207B2/example-3: camera lens, 16 elements, 91.68 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 91.68 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.4427, 4.9, (1.95906, 17.47)),  # 1
    (120.7839, 0.72, None),
    (114.7808, 6.0, (1.43875, 94.66)),
    (635.1184, 0.5, None),
    (44.8054, 11.02, (1.6779, 55.34)),  # 5
    (263.6156, 2.06, (1.80518, 25.42)),
    (37.4765, 6.33, None),
    (114.1259, 1.71, (1.84666, 23.78)),
    (62.392, 4.14, None),
    (0.0, 18.36, None),  # 10: stop
    (-43.3295, 2.8, (1.58313, 59.38)),
    (-55.7487, 2.0, None),
    (-93.1619, 2.01, (1.51742, 52.43)),
    (111.0653, 8.7, (1.755, 52.32)),
    (-62.6414, 2.0, None),  # 15
    (-47.1975, 3.52, (1.58144, 40.75)),
    (63.7514, 12.41, (1.60311, 60.64)),
    (-83.8924, 0.3, None),
    (1462.5812, 9.32, (1.59522, 67.73)),
    (-50.1714, 1.7, None),  # 20
    (155.9971, 11.13, (1.618, 63.33)),
    (-57.5258, 1.71, (1.72825, 28.46)),
    (-246.6476, 0.1, None),
    (164.3402, 8.23, (2.00272, 19.32)),
    (-82.5034, 2.01, (1.7495, 35.33)),  # 25
    (53.9988, 6.44, None),
    (260.0161, 3.02, (1.68948, 31.02)),
    (74.6498, 25.5, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 8.5561518e-06, 5.1398665e-08, 1.0894411e-08, 1.4346956e-10, -9.1281812e-12, -5.8628075e-13, -1.6582545e-14, -3.582743e-16, -8.2315072e-18, 1.1923018e-18, 6.3247475e-20, 2.607715e-21, 2.8871637e-23, -5.6518832e-24, -3.7383857e-25, 1.1415152e-27, 4.878397e-28),
    12: (0.0, 1.212344e-05, 2.6736643e-08, 1.3700993e-08, 2.0020644e-10, -9.5394724e-12, -6.4448811e-13, -1.7496621e-14, 1.9792255e-16, 1.7838262e-17, 1.2612032e-18, 3.1659589e-20, -1.3001518e-21, -1.1542345e-22, -1.7002657e-24, 2.455032e-25, -5.2443156e-27, 1.4280366e-28),
    27: (0.0, -1.6146774e-05, 2.5003537e-07, 1.4381051e-08, -2.8703685e-10, 6.4989262e-12, 4.9254012e-14, -9.5782127e-15, -3.7783369e-16, -1.1888951e-17, 2.7938055e-19, 3.4825256e-20, -1.3457714e-22, 1.6630771e-23, 3.7946948e-25, -5.9493408e-26, 0.0, 0.0),
    28: (0.0, -1.537283e-05, 1.9374519e-07, 2.0818481e-08, -3.0135642e-10, -4.9042963e-12, 9.5377905e-14, 2.9049292e-15, 2.0676125e-16, -1.4313883e-17, -1.0883303e-18, -9.2743651e-21, 1.0590982e-21, 8.7169301e-23, 2.5391756e-24, -1.8056199e-25, 0.0, 0.0),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
