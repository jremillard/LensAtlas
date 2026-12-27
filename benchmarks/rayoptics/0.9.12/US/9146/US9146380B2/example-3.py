"""US9146380B2/example-3: miniature camera lens, 7 elements, 6.53 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.53 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.747, 1.096, (1.5346, 56.1)),  # 1
    (-48.045, -0.033, None),
    (0.0, 0.103, None),  # 3: stop
    (12.736, 0.319, (1.6355, 24)),
    (5.015, 0.064, None),  # 5
    (7.63, 0.448, (1.5346, 56.1)),
    (-38.331, 0.913, None),
    (-3.541, 0.41, (1.6355, 24)),
    (-3.373, 0.048, None),
    (-174.656, 0.853, (1.6355, 24)),  # 10
    (11.683, 0.192, None),
    (5.52, 1.236, (1.5346, 56.1)),
    (5.007, 0.379, None),
    (5.697, 1.681, (1.5346, 56.1)),
    (3.8, 0.5, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.897e-03, -6.882e-04, -2.528e-04, 1.272e-05, 7.916e-07, -7.723e-07, -1.108e-07),
    2: (0.0, 1.231e-02, -1.421e-02, 5.376e-03, -1.049e-03, 9.008e-05, -2.426e-05, -3.424e-07),
    4: (0.0, 1.223e-02, -1.934e-02, 8.101e-03, -1.519e-03, 2.061e-05, -2.114e-05, 3.333e-06),
    5: (0.0, 6.11e-03, -1.198e-02, 3.663e-03, -4.14e-04, -1.961e-04, 1.129e-05, 2.827e-06),
    6: (0.0, 1.789e-02, -2.105e-03, 1.206e-03, -8.461e-05, 8.494e-06, -5.253e-08, -2.102e-06),
    7: (0.0, 9.372e-04, 1.895e-03, 8.351e-04, -4.931e-04, 1.468e-04, 4.91e-05, -2.035e-05),
    8: (0.0, -1.456e-02, 1.261e-03, 8.563e-05, -1.452e-04, 5.646e-06, 6.631e-06, 5.902e-07),
    9: (0.0, -1.1e-02, 1.78e-03, 2.576e-04, 3.745e-05, -2.163e-05, 3.806e-06, 3.019e-06),
    10: (0.0, -7.203e-03, -9.866e-04, -2.549e-04, 1.481e-05, 2.102e-06, 1.421e-06, -7.331e-07),
    11: (0.0, -5.885e-03, -1.203e-03, 1.088e-04, 3.387e-06, 3.204e-07, -4.44e-08, -3.595e-09),
    12: (0.0, -1.182e-02, -2.329e-04, -1.016e-05, 1.296e-06, 4.016e-07, 2.805e-08, -4.028e-09),
    13: (0.0, -1.028e-02, 2.672e-05, 2.75e-07, 1.701e-07, -4.949e-08, 2.449e-09, -1.387e-11),
    14: (0.0, -2.193e-02, 1.281e-03, -2.166e-05, -2.434e-07, -3.365e-10, 1.103e-11, 7.932e-12),
    15: (-4.029, -6.845e-03, 2.887e-04, -1.088e-05, 2.093e-07, 1.102e-08, -5.572e-10, 6.186e-12),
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
