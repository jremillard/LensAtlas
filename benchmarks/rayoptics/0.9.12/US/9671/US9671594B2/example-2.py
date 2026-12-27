"""US9671594B2/example-2: camera lens, 8 elements, 36.431 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 36.431 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.85025, 2.5, (1.816, 46.62)),  # 1
    (211.65751, 0.2, None),
    (27.76456, 4.01, (1.816, 46.62)),
    (-231.53413, 0.95, (1.95906, 17.47)),
    (123.04063, 2.767, None),  # 5
    (-596.5227, 0.786, (1.59282, 68.62)),
    (19.0738, 8.28, None),
    (0.0, 5.038, None),  # 8: stop
    (-78.78514, 3.5, (1.854, 40.39)),
    (-13.91031, 0.386, None),  # 10
    (-11.36364, 1.06, (1.64769, 33.79)),
    (16.66668, 7.75, (1.788, 47.37)),
    (-19.04685, 5.517, None),
    (-26.03384, 1.875, (1.51633, 64.06)),
    (-249.98924, 9.519, None),  # 15
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.816, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    9: (-1.04748686, 3.5253233e-20, 4.6724953e-06, -9.4579745e-05, 4.5349592e-05, -3.554132e-06, -3.5528516e-06, 7.0832055e-07, 1.6911617e-07, -5.2776138e-08, -3.6698698e-09, 2.1140606e-09, -2.5006965e-11, -4.4048952e-11, 2.5043998e-12, 4.2447155e-13, -3.6239901e-14, -1.3083724e-15, 1.4275599e-16),
    10: (-0.54007933, 1.5648004e-19, -4.4284786e-05, -2.8925792e-05, 6.6823059e-06, 3.2422831e-06, -1.8905913e-06, 8.5372997e-08, 1.1070417e-07, -1.6389017e-08, -2.8771602e-09, 7.0680329e-10, 2.5850819e-11, -1.4431725e-11, 2.755835e-13, 1.4262703e-13, -6.8629882e-15, -5.4848465e-16, 3.5772464e-17),
    14: (-2.6703883, -1.7347235e-19, -1.3291234e-04, 4.0047196e-05, -7.8968569e-07, -6.3846508e-06, 1.4853489e-06, 1.0992716e-07, -6.8627656e-08, 2.7332909e-09, 1.3275343e-09, -1.230933e-10, -1.185272e-11, 1.7878821e-12, 2.9403651e-14, -1.1870394e-14, 2.2139943e-16, 3.0478916e-17, -1.1724516e-18),
    15: (9.635854, 2.9970387e-19, -2.250798e-04, 2.0762828e-04, -7.2302374e-05, 6.059628e-06, 1.8663432e-06, -3.68872e-07, -1.7168511e-08, 7.9319785e-09, -8.498011e-11, -9.3022625e-11, 3.423052e-12, 6.3384205e-13, -3.2651552e-14, -2.3966426e-15, 1.455534e-16, 3.9452245e-18, -2.6367377e-19),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
