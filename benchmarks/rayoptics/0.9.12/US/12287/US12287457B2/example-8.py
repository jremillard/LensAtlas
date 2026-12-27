"""US12287457B2/example-8: camera lens, 17 elements, 32.016 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 32.016 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (544.79643, 4.0, (1.77848, 50.15)),  # 1
    (-329.40666, 0.0, None),
    (171.17685, 2.0, (1.5247, 64.05)),
    (31.15456, 16.344, None),
    (-43.20911, 1.85, (1.49206, 56.49)),  # 5
    (-153.78121, 0.893, None),
    (4223.27884, 4.163, (2.00001, 19.81)),
    (-124.9986, 2.748, None),
    (-62.76448, 1.6, (1.59266, 38.73)),
    (122.79445, 0.555, None),  # 10
    (95.27148, 17.893, (1.5927, 61.44)),
    (-34.6104, 2.0, (1.95606, 32.39)),
    (-55.01221, 0.2, None),
    (101.95591, 8.459, (1.62174, 60.32)),
    (-122.34642, 0.1, None),  # 15
    (45.86119, 5.63, (1.71107, 55.95)),
    (110.69731, 0.274, None),
    (34.28901, 9.205, (1.88038, 39.45)),
    (-1227.95231, 1.01, (1.73753, 34.32)),
    (37.98136, 1.673, None),  # 20
    (60.22716, 1.3, (1.75889, 27.06)),
    (20.35734, 9.209, None),
    (0.0, 10.535, None),  # 23: stop
    (-22.51494, 1.21, (1.86188, 21.91)),
    (-559.19731, 3.5, (1.9713, 30.87)),  # 25
    (-32.32704, 0.1, None),
    (35.2555, 6.765, (1.93472, 34.53)),
    (-54.2007, 1.21, (1.71521, 29.24)),
    (34.296, 2.0, None),
    (66.06044, 4.316, (1.8061, 40.73)),  # 30
    (-75.57744, 11.01, None),
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 1.31, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.12, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    30: (0.0, -1.605909e-05, 3.6764526e-07, -1.0351646e-08, 1.7978702e-10, -1.9824971e-12, 1.3831448e-14, -5.9045734e-17, 1.4088259e-19, -1.4383063e-22),
    31: (0.0, -9.2742747e-06, 5.3900196e-07, -1.5930881e-08, 2.848109e-10, -3.1889224e-12, 2.2459545e-14, -9.6446385e-17, 2.3063523e-19, -2.3514647e-22),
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
