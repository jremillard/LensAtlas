"""US9134508B2/embodiment-1: miniature camera lens, 3 elements, 3.96 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 3.96 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8, 3.96, None),  # 1
    (0.9953, 0.6971, (1.5238, 55.7282)),
    (4.3884, 0.1, None),
    (0.0, 0.6053, None),  # 4: stop
    (-2.6292, 0.25, (1.5238, 55.7282)),  # 5
    (3.5273, 0.3233, None),
    (-2.5964, 0.25, (1.5238, 55.7282)),
    (-5.2291, 0.7, None),
    (0.0, 0.3, (1.5098, 64.1664)),
    (0.0, 0.2243, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5172, 4.83e-02, 3.11e-02, 6.2e-02, -1.94e-02, 7.95e-02, 9.01e-02, 3.4e-03, -2.013e-01, 2.73e-01),
    3: (1.7691, 3.31e-02, 8.33e-05, 3.567e-01, -4.799e-01, -5.469e-01, 5.403e-01, 8.4537e+00, 1.06153e+01, -4.01114e+01),
    5: (0.0, -2.962e-01, 3.188e-01, -1.9411e+00, -8.6453e+00, -3.47736e+01, 2.62057e+01, 2.746955e+02, 6.804705e+02, -2.8376044e+03),
    6: (27.1168, -6.24e-02, 4.151e-01, 2.819e-01, -1.648e+00, 3.0313e+00, 2.50121e+01, 2.97051e+01, -5.41308e+01, -4.257552e+02),
    7: (-68.1045, -9.133e-01, 2.3141e+00, -4.5741e+00, 5.9859e+00, 5.7582e+00, -1.30947e+01, -7.429e-01, -7.69685e+01, 1.259e-01),
    8: (-53.8644, -3.253e-01, 5.406e-01, -6.61e-01, 4.342e-01, -2.405e-01, -1.2009e+00, 1.3057e+00, 6.3083e+00, -6.2813e+00),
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
