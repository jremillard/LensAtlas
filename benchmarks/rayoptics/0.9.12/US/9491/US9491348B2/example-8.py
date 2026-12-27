"""US9491348B2/example-8: camera lens, 9 elements, 53.61 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 53.61 / 1.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-43.052, 2.07, (1.64769, 33.8)),  # 1
    (79.562, 9.46, (1.8042, 46.5)),
    (-48.817, 0.3, None),
    (31.166, 1.0, (1.69895, 30.1)),
    (17.577, 7.84, (1.755014, 51.2)),  # 5
    (127.515, 1.58, None),
    (20745.109, 1.0, (1.487489, 70.4)),
    (20.928, 8.96, None),
    (0.0, 6.5, None),  # 9: stop
    (49.988, 7.0, (1.851348, 40.1)),  # 10
    (-37.927, 0.1, None),
    (-73.428, 2.0, (1.487489, 70.4)),
    (30.083, 7.0, None),
    (-1014.562, 7.0, (1.603111, 60.7)),
    (-17.5, 1.0, (1.805181, 25.5)),  # 15
    (-99.357, 18.7, None),
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.3606e-06, -1.22877e-08, 6.38834e-11, -1.03769e-13),
    8: (0.0, -1.68318e-06, 3.07543e-08, -1.07867e-10, 5.64967e-13),
    10: (0.0, -3.66636e-07, 1.42927e-09, -1.7287e-11, 6.40392e-13),
    11: (0.0, 2.54891e-06, -1.11423e-09, -2.12944e-11, 6.44435e-13),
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
