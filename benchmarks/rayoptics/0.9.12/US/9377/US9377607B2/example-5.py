"""US9377607B2/example-5: wide-angle lens, 13 elements, 10.31 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 10.31 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.4439, 2.4998, (1.754999, 52.32)),  # 1
    (15.3634, 5.6105, None),
    (18.5185, 2.0002, (1.772502, 49.47)),
    (8.0863, 9.0033, None),
    (-64.8476, 1.6998, (1.592824, 68.63)),  # 5
    (45.4376, 0.1001, None),
    (29.0565, 3.6769, (1.910823, 35.25)),
    (-207.619, 22.66, None),
    (0.0, 1.3, None),  # 9: stop
    (17.7525, 0.7098, (1.72825, 28.46)),  # 10
    (10.1053, 4.0002, (1.60342, 38.03)),
    (-93.4035, 3.94, None),
    (-47.5648, 0.8102, (1.816, 46.62)),
    (10.9869, 3.4274, (1.696797, 55.53)),
    (-549.1508, 4.19, None),  # 15
    (15.8897, 6.0002, (1.496999, 81.54)),
    (-16.6666, 0.9998, None),
    (-110.1994, 0.8098, (1.816, 46.62)),
    (12.1951, 7.3943, (1.496999, 81.54)),
    (-30.9338, 0.2002, None),  # 20
    (-129.7114, 0.9998, (1.834807, 42.73)),
    (83.3359, 2.0, None),
    (58.363, 3.954, (1.68893, 31.16)),
    (-1995.5386, 5.0, None),
    (0.0, 2.85, (1.516798, 64.2)),  # 25
    (0.0, 9.6696, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 3.7267061e-19, -8.8439065e-05, 2.9435581e-05, -4.7902377e-06, 1.4340851e-07, 2.6617462e-08, -2.1212626e-09, -8.3334927e-12, 5.2707207e-12, -1.3887748e-13),
    4: (-0.8569997, 5.6405173e-19, -9.0283846e-05, 5.4132171e-05, -9.5933893e-06, 2.1519239e-07, 7.1316402e-08, -5.2481346e-09, -6.7341511e-11, 1.7062328e-11, -4.5312289e-13),
    16: (0.0, 0.0, -5.230246e-05, 4.3344529e-06, -1.305124e-06, 1.7405075e-07, 8.9941596e-09, -3.5102287e-09, 1.2223924e-10, 1.5403414e-11, -8.626373e-13),
    17: (0.0, 0.0, 7.2862567e-05, 4.9750359e-06, -1.4301283e-06, 1.2784534e-07, 1.187906e-08, -2.4062998e-09, 1.6247409e-11, 1.1150065e-11, -2.9923758e-13),
    23: (0.0, 1.0323214e-19, -4.4616454e-05, 9.2800219e-06, -4.7170231e-07, -5.3111746e-08, 5.895209e-09, 9.8854431e-11, -2.096069e-11, -1.7490047e-14, 2.2714404e-14),
    24: (0.0, 0.0, -4.3119222e-05, 5.0144387e-06, 4.2428624e-07, -1.110106e-07, 2.8941441e-09, 6.3088965e-10, -3.1247406e-11, -1.1282365e-12, 6.4984415e-14),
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
