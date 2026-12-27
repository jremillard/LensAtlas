"""US8130455B2/example-4: miniature camera lens, 4 elements, 3.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.57 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.543, 0.69, (1.5447, 56.2)),
    (80.645, 0.11, None),
    (5.054, 0.37, (1.632, 23.4)),
    (1.793, 0.58, None),  # 5
    (-14.858, 0.81, (1.5447, 56.2)),
    (-1.218, 0.39, None),
    (-4.176, 0.4, (1.5447, 56.2)),
    (1.774, 0.6, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.20989, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.35094, -1.1263e-02, 7.9305e-03, 5.5558e-03, 5.8712e-03, 0.0, 0.0),
    3: (30.0, 1.3368e-02, 7.3622e-02, 1.1057e-01, -6.4125e-02, 0.0, 0.0),
    4: (25.812, -8.4316e-02, 1.2465e-01, -1.4103e-01, 3.3267e-01, -2.9113e-01, 0.0),
    5: (-1.4526, -6.6724e-03, 1.0745e-01, -1.9441e-01, 3.4628e-01, -1.9667e-01, 0.0),
    6: (-11.191, -2.1899e-02, 6.1587e-03, -2.949e-03, 4.072e-03, -6.4209e-03, 0.0),
    7: (-4.6113, -1.155e-01, 8.1022e-02, -2.3158e-02, 1.5907e-02, -6.1492e-03, 0.0),
    8: (1.2673, -1.132e-01, 7.5233e-02, -6.3941e-03, -4.3403e-03, 1.2551e-03, -1.0571e-04),
    9: (-13.449, -1.0126e-01, 4.4625e-02, -1.5411e-02, 3.0024e-03, -1.9975e-04, -4.983e-06),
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
