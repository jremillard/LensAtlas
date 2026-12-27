"""US8704937B2/example-3: miniature camera lens, 4 elements, 2.941 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.941 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.055, None),  # 1: stop
    (3.172, 0.795, (1.5447, 56.15)),
    (-2.244, 0.222, None),
    (-2.556, 0.23, (1.63469, 23.87)),
    (-89.331, 0.493, None),  # 5
    (-1.814, 0.656, (1.5447, 56.15)),
    (-1.006, 0.05, None),
    (1.284, 0.582, (1.5447, 56.15)),
    (0.752, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (6.5752, -8.7112e-02, -1.4833e-01, 1.627e-01, -2.702e-01, 0.0, 0.0),
    3: (3.3148, -1.4703e-01, 5.602e-02, 5.9613e-02, -7.1547e-02, 0.0, 0.0),
    4: (-31.503, -5.281e-01, 6.9543e-01, -2.4006e-01, -1.6901e-01, 1.1403e-01, 0.0),
    5: (-48.877, -1.4082e-01, 1.9486e-01, 2.1007e-02, -1.4125e-01, 4.9751e-02, 0.0),
    6: (-19.352, -9.4102e-02, 1.2406e-01, -2.8863e-01, 2.9268e-01, -1.0157e-01, 0.0),
    7: (-4.1515, -2.1687e-01, 2.8104e-01, -3.187e-01, 1.8798e-01, -3.9362e-02, 0.0),
    8: (-4.86, -6.3578e-02, -3.0697e-02, 4.7119e-02, -2.8292e-02, 8.8185e-03, -1.176e-03),
    9: (-3.322, -9.8387e-02, 5.3402e-02, -2.5612e-02, 7.7164e-03, -1.2631e-03, 8.1683e-05),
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
