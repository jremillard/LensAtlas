"""US10095009B2/example-6: camera lens, 13 elements, 51.53 mm, f/4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 51.53 / 4.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (91.2839, 4.3, (1.48749, 70.23)),  # 1
    (-750.7105, 0.1, None),
    (98.0341, 1.61, (1.60342, 38.03)),
    (42.295, 6.1, (1.48749, 70.23)),
    (464.531, 13.14, None),  # 5
    (-127.1629, 0.84, (1.7495, 35.33)),
    (60.0025, 1.2, None),
    (-41.2999, 0.85, (1.7859, 44.2)),
    (32.788, 1.9, (1.92286, 18.9)),
    (472.9846, 20.55, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (35.2293, 3.5, (1.65296, 36.79)),
    (207.5426, 4.57, None),
    (99.4961, 4.5, (1.497, 81.54)),
    (-17.9929, 0.3, None),  # 15
    (51.7317, 0.8, (1.84666, 23.78)),
    (20.6535, 6.18, None),
    (26.3323, 2.0, (1.59282, 68.63)),
    (89.1617, 17.24, None),
    (-128.4997, 2.64, (1.92286, 20.88)),  # 20
    (-52.14, 0.85, (1.62299, 58.16)),
    (26.0849, 5.93, None),
    (-144.0763, 4.0, (1.61293, 37)),
    (-46.6261, 17.84, None),
    (0.0, 0.6, (1.54763, 54.98)),  # 25
    (0.0, 0.81, None),
    (0.0, 0.35, (1.54763, 54.98)),
    (0.0, 0.6, (1.54763, 54.98)),
    (0.0, 0.6, (1.54763, 54.98)),
    (0.0, 0.5, None),  # 30
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -2.192971e-05, -2.6825828e-07, -1.4041431e-09, -1.3101658e-11, 2.0009875e-14),
    13: (0.0, 2.4812223e-05, -2.3807118e-07, 8.3060405e-10, -4.3238076e-11, 2.5906063e-13),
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
