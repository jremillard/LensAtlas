"""US8964309B2/example-11: miniature camera lens, 5 elements, 3.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.28, None),  # 1: stop
    (1.636, 0.45, (1.53048, 55.71)),
    (-20.0, 0.12, None),
    (0.0, 0.3, (1.63415, 23.96)),
    (2.511, 0.29, None),  # 5
    (3.101, 0.45, (1.53048, 55.71)),
    (8.333, 0.54, None),
    (-4.84, 0.5, (1.53048, 55.71)),
    (-1.325, 0.57, None),
    (-2.439, 0.35, (1.53048, 55.71)),  # 10
    (2.147, 0.55, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.038, -1.06844e-02, 4.74155e-02, -8.82139e-02, 1.16522e-01, 0.0, 0.0),
    3: (0.0, 8.54837e-03, 2.04101e-01, -2.15759e-01, 1.9202e-01, 0.0, 0.0),
    4: (0.0, -2.99553e-02, 3.61917e-01, -3.75964e-01, 1.24289e-01, 0.0, 0.0),
    5: (-25.864, 7.73761e-02, 1.6866e-01, -2.43279e-01, 1.57431e-01, -7.69841e-02, 0.0),
    6: (-47.15, -5.76778e-03, -9.87599e-02, 1.30998e-01, 1.00235e-03, -3.38219e-02, 0.0),
    7: (-49.474, -1.07549e-01, 3.15557e-02, -6.24924e-02, 5.68501e-02, -4.09334e-03, 0.0),
    8: (0.0, -5.69153e-03, -4.80032e-02, 2.67324e-02, -2.40212e-02, 1.95764e-03, 0.0),
    9: (-5.246, -8.51151e-02, 7.48039e-02, -2.46349e-02, 3.61251e-03, -2.8934e-04, 0.0),
    10: (-1.827, -6.65919e-02, 2.32721e-02, 1.78814e-04, -9.02923e-04, 6.93806e-05, 8.04271e-06),
    11: (-18.037, -7.53144e-02, 2.69268e-02, -8.86936e-03, 1.7728e-03, -2.0399e-04, 9.36126e-06),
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
