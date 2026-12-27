"""US9746649B2/example-3: camera lens, 17 elements, 16.492 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 16.492 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.44802, 1.81, (1.84661, 23.88)),  # 1
    (51.56054, 6.024, (1.618, 63.33)),
    (119.04201, 0.1, None),
    (55.79377, 6.072, (1.755, 52.32)),
    (205.02447, 0.8, None),  # 5
    (151.44478, 2.0, (1.85135, 40.1)),
    (13.37604, 8.454, None),
    (-37.83715, 1.01, (1.6968, 55.53)),
    (17.12431, 7.893, (1.90366, 31.31)),
    (-41.50609, 1.205, None),  # 10
    (-23.85142, 1.0, (1.72916, 54.68)),
    (-96.38918, 20.165, None),
    (30.53747, 4.0, (1.68893, 31.16)),
    (-577.09433, 2.0, None),
    (0.0, 3.652, None),  # 15: stop
    (30.4062, 1.01, (1.92286, 18.9)),
    (19.31761, 6.246, (1.497, 81.54)),
    (-33.0005, 0.5, None),
    (-422.28074, 3.51, (1.497, 81.54)),
    (-23.67547, 0.8, (1.79952, 42.22)),  # 20
    (31.29122, 1.671, None),
    (19.74958, 5.839, (1.62087, 63.88)),
    (-26.27159, 2.0, None),
    (-736.81576, 0.8, (1.618, 63.33)),
    (21.2942, 2.235, None),  # 25
    (-364.08563, 0.81, (1.80518, 25.42)),
    (48.68916, 2.582, (1.497, 81.54)),
    (-99.88406, 2.558, None),
    (220.56869, 3.0, (1.95906, 17.47)),
    (-79.47003, 19.687, None),  # 30
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    6: (0.0, -2.5262922e-05, 4.4097795e-06, -1.770008e-07, -1.8337577e-08, 1.7477965e-09, 4.2100081e-11, -7.9771762e-12, -5.3236937e-14, 2.2906373e-14),
    7: (-2.60742, 7.2068095e-05, 1.708336e-05, -4.3563271e-06, 6.5542961e-07, -4.6860578e-08, -1.6453238e-09, 4.587556e-10, -5.0240999e-12, -2.0232118e-12),
    13: (0.0, 2.6877347e-06, -8.6383638e-06, 1.559852e-06, -8.0520831e-08, -7.4712923e-09, 8.8374702e-10, -9.2048146e-12, -7.1357212e-13, -1.7781736e-14),
    14: (0.0, 8.6544405e-06, -6.3419377e-06, 8.3378906e-07, 1.1522855e-08, -6.684988e-09, -2.2795091e-10, 6.2326332e-11, 7.5748892e-14, -1.5294111e-13),
    22: (0.0, -5.7314144e-05, 5.6268422e-06, -5.9376227e-07, -5.0222306e-08, 1.3105598e-08, 6.0074452e-10, -2.3312863e-10, -3.5379162e-12, 2.3294931e-12),
    23: (0.0, -5.2039171e-06, 2.6858624e-06, 6.0308104e-07, -2.4897247e-07, 2.0248278e-08, 2.2021883e-09, -3.8663923e-10, -5.6426991e-12, 2.9204281e-12),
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
