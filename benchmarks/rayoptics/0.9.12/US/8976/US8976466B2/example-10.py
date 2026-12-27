"""US8976466B2/example-10: miniature camera lens, 5 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.24, None),  # 1: stop
    (2.202, 0.66, (1.70904, 53)),
    (-7.303, 0.04, None),
    (9.255, 0.29, (1.61417, 25.64)),
    (1.447, 0.36, None),  # 5
    (7.188, 0.67, (1.53463, 56.22)),
    (-5.339, 0.49, None),
    (-1.489, 0.41, (1.53463, 56.22)),
    (-0.929, 0.26, None),
    (-18.014, 0.52, (1.53463, 56.22)),  # 10
    (1.609, 0.5, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.082, 1.07486e-02, -6.78068e-03, 6.1698e-03, 0.0, 0.0),
    3: (-212.704, 4.11002e-02, -1.25773e-02, 8.42077e-03, 0.0, 0.0),
    4: (-0.168, -5.44036e-03, 7.22382e-02, -6.70269e-02, 1.88383e-02, 0.0),
    5: (-0.57, -1.36668e-01, 2.02153e-01, -1.50848e-01, 3.78136e-02, 0.0),
    6: (-92.007, 2.1774e-02, -2.05403e-02, 4.98953e-02, -1.85936e-02, 0.0),
    7: (-74.224, -6.50176e-02, 5.00292e-02, -4.20018e-02, 1.61884e-02, 0.0),
    8: (0.0, 1.72886e-02, 8.90787e-02, -4.88479e-02, 1.60684e-02, -1.86802e-03),
    9: (-2.143, -1.34593e-02, 3.45396e-03, 2.40948e-02, -5.95315e-03, -2.47719e-04),
    10: (0.0, -3.44973e-02, -6.29865e-03, 1.88036e-03, 7.39659e-04, -1.48776e-04),
    11: (-11.896, -5.47053e-02, 1.29918e-02, -3.58227e-03, 5.19652e-04, -3.30892e-05),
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
