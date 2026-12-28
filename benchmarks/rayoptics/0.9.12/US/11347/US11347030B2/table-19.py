"""US11347030B2/table-19: miniature camera lens, 7 elements, 3.797 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.797 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.588, 0.358, (1.545, 56)),  # 1
    (8.847, -0.06, None),
    (0.0, 0.12, None),  # 3: stop
    (11.245, 0.507, (1.545, 56)),
    (-4.916, 0.05, None),  # 5
    (3.509, 0.27, (1.661, 20.4)),
    (2.301, 0.424, None),
    (-74.141, 0.621, (1.545, 56)),
    (-3.772, 0.226, None),
    (-1.558, 0.3, (1.661, 20.4)),  # 10
    (-2.295, 0.05, None),
    (2.078, 0.514, (1.545, 56)),
    (2.96, 0.384, None),
    (1.506, 0.532, (1.545, 56)),
    (1.119, 0.362, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.65, None),
    (0.0, -0.046088, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -6.87139e-02, -2.65343e-03, -4.15509e-02, 3.10852e-02, -6.08135e-03, 0.0, 0.0, 0.0),
    2: (0.0, -1.41063e-01, 5.47312e-03, 5.3552e-02, -3.69744e-02, 8.63873e-03, 0.0, 0.0, 0.0),
    4: (0.0, -5.76515e-02, 5.10669e-03, 7.87667e-02, -6.66509e-02, 2.077e-02, -3.50562e-03, 0.0, 0.0),
    5: (0.0, 1.11166e-02, -2.5487e-02, 4.34636e-03, 1.58538e-03, -3.04491e-03, 4.45543e-05, 0.0, 0.0),
    6: (0.0, -1.10115e-01, 1.44245e-02, -1.44747e-02, 1.15125e-02, -3.23143e-03, -1.80795e-03, 0.0, 0.0),
    7: (0.0, -1.23015e-01, 2.32806e-02, -2.0068e-02, 1.80039e-02, -1.3886e-02, 3.46148e-03, 0.0, 0.0),
    8: (0.0, -1.90886e-02, -4.14665e-03, -4.68787e-03, -6.0942e-03, 3.6879e-03, 6.26946e-05, 0.0, 0.0),
    9: (0.0, -9.18985e-02, 9.37935e-02, -1.0703e-01, 8.13471e-02, -3.68387e-02, 6.62134e-03, 0.0, 0.0),
    10: (0.0, -1.0695e-01, 4.08189e-01, -5.87411e-01, 5.2204e-01, -2.61898e-01, 6.6513e-02, -6.47441e-03, 0.0),
    11: (0.0, -1.16537e-01, 1.99673e-01, -2.22056e-01, 1.65449e-01, -6.96212e-02, 1.47542e-02, -1.14956e-03, 0.0),
    12: (0.0, 1.51213e-02, -1.1147e-01, 7.74218e-02, -4.36571e-02, 1.62368e-02, -3.48295e-03, 3.14821e-04, 0.0),
    13: (0.0, 1.04536e-01, -1.22501e-01, 5.20529e-02, -1.32314e-02, 1.9678e-03, -1.52875e-04, 4.62834e-06, 0.0),
    14: (-1.0, -2.77492e-01, 9.44416e-02, -1.85059e-02, 2.30288e-03, -1.82048e-04, 8.52448e-06, -1.85072e-07, 0.0),
    15: (-1.0, -2.99036e-01, 1.38233e-01, -4.91065e-02, 1.18103e-02, -1.78576e-03, 1.61024e-04, -7.88048e-06, 1.6065e-07),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
