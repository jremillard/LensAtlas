"""US9170408B2/example-2: seventeen-element camera lens of unit focal length. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2463.9383, 0.55, (1.84666, 23.78)),
    (12.6248, 2.74, (1.497, 81.54)),
    (-54.5868, 0.02, None),
    (15.7172, 1.43, (1.85135, 40.1)),
    (125.379, 0.02, None),
    (10.8816, 1.17, (1.83481, 42.73)),
    (26.4713, 0.22, None),
    (14.4629, 0.2, (1.83481, 42.73)),
    (1.8758, 1.26, None),
    (-6.9358, 0.18, (1.83481, 42.73)),
    (7.1652, 0.29, None),
    (4.6115, 1.11, (1.7552, 27.51)),
    (-4.6554, 0.02, None),
    (-7.1235, 0.18, (1.83481, 42.73)),
    (5.6071, 0.54, (1.84666, 23.78)),
    (14.6307, 9.41, None),
    (0.0, 1.23, None),  # 17: stop
    (5.6821, 1.31, (1.7495, 35.04)),
    (-2.74, 0.2, (1.7725, 49.6)),
    (5.4384, 0.72, None),
    (6.046, 0.4, (1.85026, 32.27)),
    (11.6973, 0.02, None),
    (8.9605, 0.22, (1.84666, 23.78)),
    (3.2332, 0.77, (1.59522, 67.74)),
    (16.9347, 1.87, None),
    (4.1758, 0.72, (1.61772, 49.81)),
    (-66.7876, 0.2, (1.84666, 23.78)),
    (5.3276, 0.22, None),
    (4.8676, 0.87, (1.56867, 58.5)),  # 29: asphere
    (-5.4878, 0.49, None),  # 30: asphere
    (0.0, 5.95, (1.51632, 64.0)),
    (0.0, 0.0, (1.51632, 64.0)),
    (0.0, 0.63, None),
]

ASPHERES = {  # K, then A3 to A16
    29: (-6.2869077,
         -1.0844255e-05, 8.2759477e-04, 4.6745622e-03, -2.598356e-03, -5.0763555e-03, 7.7142091e-03, -3.9933274e-03,
         -1.3910294e-06, 8.4310867e-04, -9.9767685e-06, -4.7563736e-04, 3.2918184e-04, -9.6845844e-05, 1.1049226e-05),
    30: (-3.5445616,
         -3.2772618e-07, -1.5184073e-03, -2.5744063e-04, 2.6007514e-04, -2.692139e-04, 1.4617047e-04, -4.4678779e-05,
         -4.682655e-05, 3.7357299e-05, 2.0973727e-05, -4.1913875e-05, 2.4430891e-05, -6.6835189e-06, 7.31088e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0 / 1.66)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=38.2, flds=[0.0, 38.2])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 17:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()

print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl}))
