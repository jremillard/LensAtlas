"""US7394601B2/example-7: telephoto lens, 15 elements, 294 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 294 / 4.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (0.0, 3.3, (1.586, 58.6)),  # 1
    (0.0, 0.15, None),
    (180.91, 8.0, (1.58808, 62.1)),
    (-233.927, 0.15, None),
    (61.72, 9.98, (1.566, 63.5)),  # 5
    (364.26, 1.58, 1.89349),
    (20917.13, 0.98, None),
    (-684.184, 3.4, (1.85, 23)),
    (84.195, 0.15, None),
    (47.964, 7.89, (1.50739, 59)),  # 10
    (115.288, 4.17, None),
    (41.271, 3.0, (1.885, 41)),
    (31.864, 12.48, None),
    (0.0, 4.0, None),  # 14: stop
    (180.508, 2.87, (1.79136, 24.6)),  # 15
    (-307.11, 2.0, (1.885, 41)),
    (81.708, 31.87, None),
    (66.734, 1.6, (1.85, 23)),
    (23.734, 6.38, (1.60728, 36)),
    (-107.697, 0.15, None),  # 20
    (91.352, 3.71, (1.85911, 26.1)),
    (-57.206, 1.5, (1.78, 50)),
    (27.071, 8.29, None),
    (-36.781, 1.5, (1.78, 50)),
    (-105.589, 0.15, None),  # 25
    (52.467, 11.13, (1.50513, 60.9)),
    (-18.503, 1.8, (1.487, 70.4)),
    (-87.737, 72.172922, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.1818e-08, -1.20229e-11, 2.50052e-17, 2.04744e-19),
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
    sm.add_surface(
        [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
    )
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
