"""US12613397B2/example-11: camera lens, 13 elements, 56.71 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 56.71 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-104.9851, 1.5005, (1.60562, 43.88)),  # 1
    (45.6368, 4.6429, None),
    (56.0251, 6.0003, (1.80225, 45.45)),
    (-360.0544, 8.29, None),
    (56.3702, 7.4604, (1.59349, 67.33)),  # 5
    (-69.849, 1.5005, (1.6727, 32.17)),
    (-214.7762, 5.2554, None),
    (0.0, 7.1657, None),  # 8: stop
    (-48.4997, 1.5102, (1.738, 32.33)),
    (36.8831, 3.7567, (2.00272, 19.32)),  # 10
    (148.6751, 4.8873, None),
    (-36.0999, 1.0003, (1.64769, 33.84)),
    (121.9219, 0.3061, None),
    (98.6177, 6.2984, (1.6935, 53.2)),
    (-38.6205, 1.5, None),  # 15
    (79.0409, 1.2501, (1.738, 32.33)),
    (43.0602, 13.492, (1.497, 81.54)),
    (-30.3373, 1.5, None),
    (52.2076, 7.7147, (2.00069, 25.46)),
    (-112.2028, 1.5202, (1.7888, 28.43)),  # 20
    (30.0982, 13.8385, None),
    (-65.8647, 1.0004, (1.94595, 17.98)),
    (-138.2921, 18.8338, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.115, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 6.0246848e-07, 5.3758084e-10, -4.8956611e-13, 7.2466372e-15, -9.2212175e-18, -4.321341e-20, -1.1410614e-22, 8.5519999e-25, -9.8707007e-28),
    4: (0.0, -1.6016483e-07, -2.8345217e-10, 5.6586039e-12, -1.4111265e-14, -3.034878e-17, 1.7680421e-19, -1.6505747e-22, -2.6511387e-25, 4.1390939e-28),
    14: (0.0, -7.369319e-06, 3.7626865e-09, 6.8793976e-11, -4.148789e-13, 8.3611542e-16, -1.821768e-19, -3.2085114e-21, 1.0552196e-23, -3.1898168e-26),
    15: (0.0, 4.9239754e-06, 4.2591397e-09, 3.6590867e-11, -4.711456e-14, -1.7527013e-16, 8.1207994e-19, -4.0699041e-21, 1.7595802e-23, -3.9077483e-26),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
