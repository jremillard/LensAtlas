"""USRE47014E/example-3: miniature camera lens, 5 elements, 4.766 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.766 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.315, 0.56, (1.535, 56.2)),
    (-5.667, 0.156, None),
    (14.2, 0.295, (1.634, 23.9)),
    (2.35, 0.485, None),  # 5
    (7.54, 0.428, (1.5434, 56)),
    (98.257, 0.446, None),
    (-1.386, 0.652, (1.5434, 56)),
    (-1.005, 0.1, None),
    (5.111, 0.882, (1.535, 56.2)),  # 10
    (1.478, 0.8, None),
    (0.0, 0.3, (1.51633, 64.12)),
    (0.0, 0.84091, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.0609735e-02, -8.663575e-03, -4.1092465e-02, 1.4610217e-02, 0.0, 0.0, 0.0),
    3: (0.0, 2.9740191e-02, -5.877775e-02, -2.2460108e-02, 2.5927431e-02, 0.0, 0.0, 0.0),
    4: (0.0, 5.7597969e-02, -3.2080574e-02, -8.306418e-03, 2.65503e-02, 0.0, 0.0, 0.0),
    5: (0.0, 3.7999286e-03, 2.0353948e-02, -9.8598681e-03, 1.0758619e-02, 0.0, 0.0, 0.0),
    6: (0.0, -6.3793469e-02, 5.5178545e-03, -6.41788e-03, 8.1174025e-03, 0.0, 0.0, 0.0),
    7: (0.0, -3.1834097e-02, -4.8702563e-03, -2.5983774e-03, 2.0212526e-03, 0.0, 0.0, 0.0),
    8: (-0.4619444, 6.9350049e-02, -5.1916822e-03, 1.8682594e-02, -8.942917e-03, 1.3942614e-03, 0.0, 0.0),
    9: (-1.013112, 8.1085778e-02, -4.1721302e-02, 2.3744754e-02, -3.800429e-03, 7.4937061e-05, 0.0, 0.0),
    10: (-82.92241, -2.6011142e-02, -7.7102124e-03, 6.1622809e-03, -1.5640982e-03, 1.3063488e-05, 5.5529881e-05, -6.29965e-06),
    11: (-8.246814, -4.5770587e-02, 1.2151448e-02, -3.1734309e-03, 6.1093272e-04, -8.7817174e-05, 7.8389771e-06, -3.1638966e-07),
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
