"""US8004777B2/example-16: miniature camera lens, 4 elements, 5.59 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.59 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (5.013, 1.682, (1.5891, 61.1)),
    (-3.803, 0.059, None),
    (5.776, 0.727, (1.7847, 26.3)),
    (2.255, 0.796, None),  # 5
    (-20.803, 2.209, (1.5305, 55.7)),
    (-2.08, 0.28, None),
    (4.289, 0.807, (1.5305, 55.7)),
    (1.416, 1.0, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.304034, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-15.6962, 8.70084e-03, -6.06257e-03, 1.02547e-03, -2.52792e-04, 0.0),
    3: (-9.14744, -1.73443e-02, 1.42694e-03, -4.40464e-04, -8.9903e-06, 0.0),
    4: (-2.32448, -1.84601e-02, 5.12846e-03, -7.23612e-04, 6.38472e-05, 0.0),
    5: (-3.28527, -3.44233e-03, 4.69805e-03, -8.20006e-04, 8.16849e-05, 0.0),
    6: (28.4835, 9.09231e-04, -4.58729e-03, 2.09311e-03, -2.52628e-04, 0.0),
    7: (-1.58784, 1.19636e-03, 5.04717e-04, -5.86183e-04, 2.06283e-04, -1.71318e-05),
    8: (-25.615, -5.12895e-02, 1.08607e-02, -1.00092e-03, 4.72232e-05, -9.42026e-07),
    9: (-3.81552, -3.08506e-02, 5.72495e-03, -6.73766e-04, 4.33641e-05, -1.10541e-06),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
