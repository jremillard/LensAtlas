"""US9671594B2/example-5: camera lens, 9 elements, 36.267 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 36.267 / 2.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.89272, 2.75, (1.883, 40.76)),  # 1
    (187.96992, 0.1, None),
    (26.01558, 4.135, (1.755, 52.32)),
    (-609.75609, 1.551, (1.89286, 20.36)),
    (89.28571, 3.543, None),  # 5
    (-125.0, 0.8, (1.755, 52.32)),
    (18.96981, 5.772, None),
    (0.0, 4.78, None),  # 8: stop
    (61.55661, 3.125, (1.61881, 63.85)),
    (-30.91112, 0.216, None),  # 10
    (-37.61021, 4.385, (1.7725, 49.6)),
    (-11.38591, 0.86, (1.60342, 38.03)),
    (27.78179, 6.012, (1.7725, 49.6)),
    (-27.78179, 5.525, None),
    (-14.20456, 1.35, (1.51633, 64.06)),  # 15
    (-50.66726, 8.877, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.788, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    9: (-1.04748686, 1.0115006e-18, -1.3165124e-04, 1.9864048e-04, -1.5592018e-04, 5.0969227e-05, -3.790189e-06, -1.5179938e-06, 2.5889922e-07, -2.1719047e-08, 1.6925321e-08, -1.9875429e-09, -9.1466118e-10, 1.8614035e-10, 8.8499641e-12, -4.1551719e-12, 1.298453e-13, 2.9156959e-14, -1.8838649e-15),
    10: (-0.54007933, 7.4014868e-18, -1.0591723e-04, 2.7139082e-04, -2.8360138e-04, 1.4382447e-04, -3.2893345e-05, -2.8480353e-07, 1.6919426e-06, -2.2945813e-07, -2.9769481e-08, 8.4684337e-09, 8.2910612e-11, -1.4963737e-10, 5.1515639e-12, 1.4242084e-12, -8.5006961e-14, -5.8470074e-15, 4.4741056e-16),
    15: (-2.6703883, -2.9240442e-18, 1.5654574e-05, 2.1066661e-04, -9.2741652e-05, 1.1173554e-05, 2.0039629e-06, -6.6806357e-07, 2.2249742e-08, 1.210447e-08, -1.3857419e-09, -5.84786e-11, 1.9301318e-11, -7.8989253e-13, -9.3856176e-14, 1.0595178e-14, -8.4857606e-17, -3.5453016e-17, 1.4314625e-18),
    16: (9.635854, -5.8480884e-18, 2.2881974e-04, 5.0544435e-05, -3.3960467e-05, 7.1920359e-06, -5.9870083e-07, -1.0519012e-07, 3.3951885e-08, -1.4624426e-09, -5.7559375e-10, 6.9003672e-11, 3.400972e-12, -8.9320518e-13, 1.0615972e-14, 4.9447358e-15, -1.8698012e-16, -1.0053299e-17, 5.2516586e-19),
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
