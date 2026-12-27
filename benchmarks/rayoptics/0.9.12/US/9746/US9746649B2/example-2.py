"""US9746649B2/example-2: camera lens, 17 elements, 16.492 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 16.492 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.44254, 1.81, (1.84661, 23.88)),  # 1
    (48.31867, 6.0, (1.618, 63.33)),
    (95.72888, 0.1, None),
    (49.20902, 6.512, (1.755, 52.32)),
    (154.36104, 1.0, None),  # 5
    (166.66082, 2.0, (1.85135, 40.1)),
    (12.87033, 8.647, None),
    (-37.26424, 1.01, (1.6968, 55.53)),
    (16.63285, 7.779, (1.90366, 31.31)),
    (-47.15324, 1.412, None),  # 10
    (-23.28964, 1.0, (1.72916, 54.68)),
    (-53.90192, 19.982, None),
    (32.79803, 4.0, (1.68893, 31.16)),
    (-435.72457, 2.0, None),
    (0.0, 3.25, None),  # 15: stop
    (25.23382, 1.01, (1.92286, 18.9)),
    (17.17597, 6.399, (1.497, 81.54)),
    (-36.90322, 0.5, None),
    (-105.78645, 3.51, (1.497, 81.54)),
    (-20.26114, 0.8, (1.79952, 42.22)),  # 20
    (27.63093, 1.254, None),
    (18.78974, 6.322, (1.62087, 63.88)),
    (-21.61987, 2.0, None),
    (972.23964, 0.8, (1.618, 63.33)),
    (21.0878, 1.955, None),  # 25
    (192.68481, 0.81, (1.80518, 25.42)),
    (45.24288, 2.2, (1.497, 81.54)),
    (-597.47357, 2.77, None),
    (-167.22535, 3.0, (1.95906, 17.47)),
    (-47.02002, 19.692, None),  # 30
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 0.508, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    6: (0.0, -2.079066e-05, 5.0301042e-06, -2.2580782e-07, -2.114704e-08, 1.8971048e-09, 4.6926156e-11, -8.0097565e-12, -5.679711e-14, 2.311429e-14),
    7: (-1.65707483, 3.4578052e-05, 1.7338444e-05, -3.9506743e-06, 6.3384844e-07, -4.6708214e-08, -1.6027268e-09, 4.5667638e-10, -4.3832129e-12, -2.2424127e-12),
    13: (0.0, -1.2805886e-06, -8.4541158e-06, 1.5320931e-06, -8.3453051e-08, -6.8558113e-09, 9.0350379e-10, -9.6794672e-12, -1.0444535e-12, -1.2103292e-15),
    14: (0.0, 7.9960282e-07, -6.4319161e-06, 8.1815014e-07, 1.8444749e-08, -7.1598897e-09, -2.1326637e-10, 6.2609571e-11, 3.1119769e-13, -1.6732195e-13),
    22: (0.0, -6.9438028e-05, 5.1694854e-06, -5.3141923e-07, -5.4939173e-08, 1.3456267e-08, 6.2400311e-10, -2.3068662e-10, -3.650248e-12, 2.2954541e-12),
    23: (0.0, 4.2172253e-07, 2.4603725e-06, 5.6813906e-07, -2.5134824e-07, 2.1034835e-08, 2.2589783e-09, -3.9432402e-10, -5.8112435e-12, 2.9647347e-12),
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
