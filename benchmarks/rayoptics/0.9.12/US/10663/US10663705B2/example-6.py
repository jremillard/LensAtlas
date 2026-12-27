"""US10663705B2/example-6: camera lens, 13 elements, 16.66 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 16.66 / 1.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (15.866, 6.97, None),
    (28.845, 4.31, (1.84666, 23.78)),
    (107.478, 1.2, (1.437, 95)),
    (18.949, 14.69, None),  # 5
    (-18.993, 3.0, (1.48749, 70.23)),
    (-21.079, 3.58, (1.59551, 39.24)),
    (25.0, 4.98, (1.618, 63.33)),
    (-108.625, 1.1, None),
    (0.0, 1.4, None),  # 10: stop
    (34.431, 5.13, (1.7432, 49.34)),
    (-58.517, 0.2, None),
    (120.039, 5.09, (1.437, 95)),
    (-34.477, 0.4, None),
    (60.59, 1.2, (1.85478, 24.8)),  # 15
    (21.916, 3.0, (1.72916, 54.68)),
    (21.005, 6.28, None),
    (26.689, 5.5, (1.79952, 42.22)),
    (832.96, 2.6, None),
    (42.13, 1.2, (1.84666, 23.78)),  # 20
    (26.461, 3.62, None),
    (149.304, 2.95, (1.85135, 40.1)),
    (-67.374, 15.24, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.50334e-06, 2.70556e-11, 0.0, 0.0),
    2: (-0.411, 1.28017e-06, 4.80963e-09, 0.0, 0.0),
    11: (0.0, -4.87988e-06, 1.17476e-08, -6.75147e-12, 0.0),
    12: (0.0, 1.59393e-05, 8.2811e-09, 2.14937e-12, 0.0),
    23: (0.0, 8.94284e-06, -9.84673e-09, 1.433e-10, -1.25485e-13),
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
