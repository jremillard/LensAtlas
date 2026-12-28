"""USRE47027E/example-2: miniature camera lens, 5 elements, 4.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.3 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.914, 0.8, (1.5346, 56.2)),
    (-4.55, 0.0316, None),
    (13.532, 0.341, (1.6142, 25.6)),
    (2.004, 0.487, None),  # 5
    (50.0, 0.461, (1.5346, 56.2)),
    (-15.274, 0.231, None),
    (-2.309, 0.66, (1.5346, 56.2)),
    (-1.155, 0.03, None),
    (70.0, 1.06, (1.5346, 56.2)),  # 10
    (1.531, 0.38, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.622, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.05, 2.815e-03, 1.44e-02, -3.03e-02, 0.0, 0.0, 0.0),
    3: (0.0, 4.41e-02, -7.01e-02, 3.583e-03, 0.0, 0.0, 0.0),
    4: (-41.0, -2.05e-02, 5.17e-02, -7.66e-02, 3.52e-02, 0.0, 0.0),
    5: (0.0, -9.62e-02, 1.891e-01, -1.906e-01, 1.289e-01, -3.43e-02, 0.0),
    6: (147.0, -9.32e-02, -2.63e-02, 4.7e-02, -1.86e-02, 1.19e-02, 0.0),
    7: (0.0, -7.15e-02, 1.61e-02, -3.81e-02, 1.32e-02, 5.08e-03, 0.0),
    8: (1.38, 6.86e-02, 1.84e-02, -3.5e-02, 9.312e-03, 2.952e-03, 0.0),
    9: (-2.7, -3.83e-02, 1.52e-02, 1.21e-02, -7.534e-03, 1.282e-03, 0.0),
    10: (0.0, -9.02e-02, 1.266e-02, 3.429e-03, -9.405e-04, 0.0, 0.0),
    11: (-7.2, -5.29e-02, 1.555e-02, -4.154e-03, 6.797e-04, -6.219e-05, 2.232e-06),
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
