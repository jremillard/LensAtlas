"""US10935757B2/embodiment-1: miniature camera lens, 6 elements, 4.066 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.066 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.029, 0.418, (1.545, 55.93)),
    (7.258, 0.03, None),
    (3.701, 0.217, (1.64, 23.529)),
    (3.183, 0.345, None),  # 5
    (-4.257, 0.21, (1.923, 18.897)),
    (-11.445, 0.09, None),
    (5.569, 0.489, (1.535, 56.093)),
    (-13.256, 0.836, None),
    (-56.837, 0.62, (1.729, 54.68)),  # 10
    (-1.828, 0.64, None),
    (-1.359, 0.25, (1.535, 56.093)),
    (4.915, 0.374, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.24872, 3.4137e-03, 8.5114e-03, -2.1118e-02, 1.6463e-02, 2.643e-04, -1.2962e-02, 1.275e-02),
    3: (-140.0, -2.2048e-02, 2.8086e-03, 1.6018e-02, 6.921e-03, 4.3489e-04, -3.1904e-03, 1.1059e-02),
    4: (-25.66, -3.8694e-02, -1.3708e-02, 1.7309e-02, 3.0694e-02, 4.4824e-03, -1.0154e-02, -1.4271e-03),
    5: (-0.56402, -5.2935e-02, -3.5199e-02, 2.548e-03, 1.2604e-02, -7.1994e-03, -4.5014e-03, 1.1613e-02),
    6: (13.411, 2.4863e-03, -1.635e-02, 4.094e-04, 1.5082e-03, -1.0054e-02, 1.9003e-03, 2.1659e-02),
    7: (80.701, -4.6826e-02, 5.2591e-02, 9.0952e-03, -1.9244e-02, 6.8256e-03, -2.0426e-03, 2.475e-03),
    8: (-88.101, -9.5054e-02, 4.0524e-02, 8.7623e-04, -6.5478e-04, -2.3738e-04, -3.2044e-04, -3.8275e-04),
    9: (72.089, -6.2784e-02, -1.2839e-03, -6.0559e-03, 5.0071e-03, 1.8392e-05, -2.9736e-04, 3.4478e-04),
    10: (0.0, -3.0185e-02, 1.0623e-02, -2.8496e-03, -5.7114e-05, 4.2101e-05, 2.3546e-05, -3.6283e-06),
    11: (-0.58709, 2.3527e-02, 5.3912e-03, -5.3417e-04, 1.7679e-04, -3.5476e-05, -3.3589e-06, 8.4431e-07),
    12: (-3.2348, -1.757e-02, 4.5921e-03, 1.4147e-04, -5.587e-05, -6.1889e-06, 1.3555e-06, -6.0365e-08),
    13: (1.265, -3.156e-02, 3.4181e-03, -3.1124e-04, 2.5676e-05, -6.2541e-06, 6.9343e-07, -2.7071e-08),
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
