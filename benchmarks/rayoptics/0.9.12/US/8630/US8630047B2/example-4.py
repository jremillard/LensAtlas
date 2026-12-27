"""US8630047B2/example-4: miniature camera lens, 3 elements, 2.85 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.85 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.006, 0.468, (1.5251, 56)),
    (3.705, 0.493, None),
    (-2.996, 0.29, (1.6142, 26)),
    (42.855, 0.301, None),  # 5
    (1.491, 0.798, (1.5251, 56)),
    (1.585, 0.1, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.191e-02, -2.284e-01, 7.89e-01, -1.164e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.31e-02, -3.523e-01, 1.107e+00, -2.755e+00, 2.303e+00, -2.768e+00, 0.0),
    4: (0.0, -7.447e-01, -2.7e-01, 1.437e+01, -7.679e+01, 1.709e+02, -1.35e+02, -2.604e+01),
    5: (0.0, -1.217e+00, 2.922e+00, -3.628e+00, -8.85e-01, 9.65e+00, -7.188e+00, -4.541e-02),
    6: (-13.86, -4.643e-01, 1.032e-01, -3.742e-02, 3.7e-03, 6.688e-03, 1.137e-02, 2.661e-02),
    7: (0.0, -3.548e-01, 7.583e-02, 1.624e-02, -3.585e-02, -1.212e-03, 1.097e-02, -3.207e-03),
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
