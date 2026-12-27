"""US8988794B2/example-2: miniature camera lens, 4 elements, 2.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (2.06, 0.72, (1.53048, 55.71)),
    (-5.059, 0.07, None),
    (-81.306, 0.29, (1.63415, 23.96)),
    (3.733, 0.41, None),  # 5
    (-3.376, 0.73, (1.53048, 55.71)),
    (-0.792, 0.16, None),
    (22.199, 0.54, (1.53048, 55.71)),
    (0.922, 0.73, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.502, -4.92101e-02, 1.04726e-01, -7.28218e-01, 1.51279e+00, -1.41668e+00, 0.0),
    3: (-6.822, -3.83845e-01, 4.038e-01, 1.23798e-01, -8.19376e-01, 3.99327e-01, 0.0),
    4: (600.283, -3.66039e-01, 3.08151e-01, 4.65487e-01, -8.25242e-01, 3.51559e-01, 0.0),
    5: (-8.086, -1.01925e-03, -1.09544e-01, 3.47752e-01, -3.43013e-01, 1.41171e-01, 0.0),
    6: (-2.479, 1.3807e-02, 8.36183e-02, -2.77508e-01, 2.69411e-01, -1.27419e-01, 0.0),
    7: (-3.164, -1.47836e-01, 2.01287e-01, -2.55e-01, 1.64134e-01, -3.80057e-02, 0.0),
    8: (-95.838, -1.63747e-02, -7.64721e-02, 4.51689e-02, -9.60983e-03, 7.35634e-04, 9.73765e-07),
    9: (-5.412, -6.1202e-02, 1.71576e-02, -4.66505e-03, 5.34481e-04, -3.9534e-05, 2.56067e-06),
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
