"""US10088653B2/example-9: miniature camera lens, 5 elements, 3.07 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.07 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.0528, 0.4445, (1.53, 55.9)),  # 1: stop
    (2.3783, 0.1986, None),
    (-395.9684, 0.2199, (1.54, 56.1)),
    (-21.0883, 0.2628, None),
    (-141.3412, 0.2414, (1.64, 23.5)),  # 5
    (5.4324, 0.2944, None),
    (3.5794, 0.6542, (1.54, 56.1)),
    (-1.2754, 0.26, None),
    (-0.791, 0.2422, (1.54, 56.1)),
    (-2129.6477, 0.189, None),  # 10
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.3333, None),
    (0.0, -0.010094, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2594, 1.0004e-01, 9.5026e-01, -7.7991e+00, 3.887e+01, -1.0987e+02, 1.6434e+02, -1.0102e+02),
    2: (-23.0258, 1.9437e-01, -3.0378e-01, -8.1276e-01, 7.0244e+00, -2.7642e+01, 3.9638e+01, -1.3109e+01),
    3: (97.4473, -2.7912e-01, 1.2868e+00, -1.439e+01, 7.5322e+01, -2.2306e+02, 3.3893e+02, -1.8368e+02),
    4: (164.8979, -2.0303e-01, -6.7207e-01, 8.7067e+00, -5.2996e+01, 1.7468e+02, -2.9375e+02, 2.1071e+02),
    5: (-86.3703, -6.4695e-01, 5.7521e-01, 5.9838e-01, -1.1169e+01, 3.6162e+01, -5.3075e+01, 3.0083e+01),
    6: (4.2096, -6.4195e-01, 1.0002e+00, -1.913e+00, 2.4726e+00, -1.5747e+00, 4.3981e-01, -4.4262e-02),
    7: (-5.864, -2.2797e-01, 2.1419e-01, -2.7544e-01, 1.4713e-01, -1.8368e-02, -6.1964e-03, 1.3254e-03),
    8: (-10.6692, -3.9375e-01, 7.2906e-01, -6.512e-01, 3.2069e-01, -8.8561e-02, 1.2699e-02, -7.3236e-04),
    9: (-1.1544, 2.2101e-01, -5.2639e-02, 6.1305e-03, -3.4212e-04, 8.5771e-06, -7.5264e-09, 8.5296e-09),
    10: (-83.8496, 1.3042e-02, -2.7313e-02, 6.3772e-03, -6.2344e-04, 2.7873e-05, -5.2283e-07, 2.697e-08),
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
