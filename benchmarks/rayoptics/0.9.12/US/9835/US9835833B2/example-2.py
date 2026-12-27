"""US9835833B2/example-2: wide-angle lens, 12 elements, 12.37 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 12.37 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.7138, 2.5, (1.620411, 60.29)),  # 1
    (16.7473, 9.0, None),
    (75.105, 2.0, (1.517598, 63.5)),
    (14.3758, 4.0, None),
    (56.5539, 4.0, (1.882997, 40.76)),  # 5
    (205.9076, 0.4, None),
    (250.0, 1.5, (1.568672, 58.5)),
    (17.1167, 4.74, None),
    (36.2716, 8.01, (1.903658, 31.32)),
    (-12.6574, 1.5, (1.739998, 28.3)),  # 10
    (-23440.1546, 2.0, None),
    (0.0, 3.5, None),  # 12: stop
    (49.999, 2.01, (1.834, 37.16)),
    (12.1258, 7.0, (1.496999, 81.54)),
    (-37.0879, 1.0, None),  # 15
    (43.1376, 7.15, (1.603112, 60.64)),
    (-17.587, 4.55, None),
    (-23.3217, 2.5, (1.8061, 40.4)),
    (-27.4967, 1.5, None),
    (-213.4988, 1.51, (1.805181, 25.42)),  # 20
    (31.2496, 5.0, (1.496999, 81.54)),
    (-54.7325, 12.29, None),
    (0.0, 1.22, (1.516798, 64.2)),
    (0.0, 0.998311, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.1675564, -4.1142818e-05, 1.0478726e-04, 9.604475e-07, -7.5189384e-07, 3.7115233e-09, 6.89011e-09, -2.0907708e-10, -4.8208552e-11, 4.3130175e-12, 1.1007266e-13, -4.3353775e-14, 1.545715e-15, 2.9467643e-16, -3.0880869e-17, 4.6925471e-19, 7.325732e-20, -4.1668229e-21, 6.9022354e-23),
    8: (-2.6708937, -3.6877045e-05, 1.5508029e-04, 5.4486186e-05, -1.4541218e-05, -3.0191064e-06, 2.350131e-06, -4.736985e-07, 2.852019e-08, 2.9193494e-09, -6.1761937e-10, 1.0192064e-10, -1.5493564e-11, 3.8468302e-14, 3.3131538e-13, -4.4526422e-14, 2.599228e-15, -7.5026027e-17, 1.0049307e-18),
    18: (-1.10556905, 2.3434678e-04, -3.9829454e-06, 5.0738342e-07, 1.7566283e-07, 5.7939923e-09, -2.8249169e-09, -8.616589e-11, -2.0892805e-11, 5.1320819e-12, -1.5319697e-13, 3.7219831e-14, -1.2304123e-15, -1.0071454e-16, -9.356473e-17, 9.9399854e-18, -5.2313268e-20, -2.1991716e-20, 7.2227557e-22),
    19: (-2.4731264, 2.6974211e-04, 2.1843114e-05, 2.764147e-06, 9.1499598e-08, 3.1209757e-09, -5.1790404e-09, 3.3446068e-10, -3.7715015e-12, -1.2876017e-13, 2.3549564e-13, -6.5426596e-15, -3.974073e-15, 4.4818406e-16, -1.0681782e-17, -4.3965543e-18, 6.6810542e-19, -3.7607494e-20, 7.8507871e-22),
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
