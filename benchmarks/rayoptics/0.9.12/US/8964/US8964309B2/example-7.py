"""US8964309B2/example-7: miniature camera lens, 5 elements, 3.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.22, None),  # 1: stop
    (1.823, 0.46, (1.53048, 55.71)),
    (-18.91, 0.14, None),
    (0.0, 0.3, (1.63415, 23.96)),
    (2.391, 0.27, None),  # 5
    (2.565, 0.46, (1.53048, 55.71)),
    (10.769, 0.7, None),
    (-7.435, 0.45, (1.53048, 55.71)),
    (-1.107, 0.37, None),
    (-2.187, 0.31, (1.53048, 55.71)),  # 10
    (1.65, 0.55, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.026, 2.12528e-03, -1.70976e-03, 3.36107e-03, -1.13367e-03, 0.0, 0.0),
    3: (0.0, 1.25153e-02, 1.35944e-01, -1.94045e-01, 8.74649e-02, 0.0, 0.0),
    4: (0.0, -5.53431e-02, 3.15721e-01, -4.32922e-01, 1.98269e-01, 0.0, 0.0),
    5: (-18.6, 1.16418e-02, 1.66793e-01, -2.05987e-01, 7.69319e-02, 1.61737e-03, 0.0),
    6: (-32.522, 3.5156e-02, -1.28433e-01, 1.24902e-01, -3.4311e-02, -1.10491e-03, 0.0),
    7: (1.661, -9.03413e-02, 2.92763e-02, -5.91969e-02, 4.20709e-02, -2.16715e-03, 0.0),
    8: (0.0, -4.79186e-02, -7.43705e-04, 1.57914e-02, -2.85907e-02, 8.09489e-03, 0.0),
    9: (-4.519, -9.75737e-02, 7.48277e-02, -2.14032e-02, 4.11549e-03, -5.32144e-04, 0.0),
    10: (-6.471, -7.49255e-02, 2.33301e-02, 3.42532e-04, -7.80588e-04, 8.97567e-05, -2.84149e-06),
    11: (-13.814, -7.02329e-02, 2.64395e-02, -8.74225e-03, 1.7365e-03, -2.0611e-04, 1.13477e-05),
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
