"""US8654242B2/example-8: miniature camera lens, 4 elements, 3.83 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.83 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (3.182, 0.668, (1.5447, 56.15)),
    (-2.913, 0.05, None),
    (3.967, 0.3, (1.632, 23.41)),
    (1.575, 0.879, None),  # 5
    (-9.756, 1.02, (1.5447, 56.15)),
    (-1.928, 0.435, None),
    (1.186, 0.4, (1.5447, 56.15)),
    (0.75, 0.8, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-4.5758, -2.8424e-02, -3.9239e-02, -1.2479e-02, 1.4456e-02, -2.1717e-02),
    3: (-0.74241, -2.7292e-02, -7.6425e-03, -1.8638e-02, 1.0818e-02, -9.7311e-03),
    4: (-14.695, -5.9815e-02, 7.3392e-02, -2.6102e-03, -1.3526e-02, 4.2023e-03),
    5: (-5.2113, 2.6371e-02, 4.6057e-03, 1.1422e-02, -3.2746e-03, -5.12e-04),
    6: (30.0, 3.0411e-02, -3.886e-02, 1.5273e-02, -2.4488e-03, -5.4631e-04),
    7: (-0.99516, 1.4879e-03, 1.148e-02, -1.5562e-02, 6.2762e-03, -9.6329e-04),
    8: (-4.4069, -1.3395e-01, 3.2661e-02, -5.1361e-03, 7.1764e-04, -5.5404e-05),
    9: (-2.7724, -9.4378e-02, 2.9651e-02, -6.0688e-03, 6.8145e-04, -3.1543e-05),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
