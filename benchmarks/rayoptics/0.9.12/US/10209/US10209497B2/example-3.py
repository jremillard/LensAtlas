"""US10209497B2/example-3: wide-angle lens, 7 elements, 2.391 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.391 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.69505, 1.014, (1.78957, 49.04)),  # 1
    (3.48138, 1.288, None),
    (56.3431, 0.732, (1.53112, 55.3)),
    (3.68222, 3.268, None),
    (27.79211, 2.253, (1.90043, 37.37)),  # 5
    (-8.68247, 2.006, None),
    (0.0, 0.402, None),  # 7: stop
    (8.20705, 1.577, (1.53112, 55.3)),
    (-2.66149, 0.225, None),
    (-3.44691, 0.563, (1.72532, 28.73)),  # 10
    (13.26282, 0.225, None),
    (5.19569, 2.254, (1.497, 81.54)),
    (-3.80329, 0.225, None),
    (-10.36119, 1.014, (1.6336, 23.61)),
    (-26.19966, 3.052, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -7.8080107e-18, 3.8760761e-02, -1.2640828e-02, 1.1237764e-03, 1.0649668e-04, -6.6165987e-05, 6.9566927e-05, -2.5707626e-05, 1.5063679e-06, 3.5612923e-07),
    4: (-2.3085677, 2.8221285e-03, 3.7858538e-02, 3.6770295e-03, -9.0015864e-03, 1.5938193e-03, 2.0631361e-03, -1.0525901e-03, -4.551158e-05, 9.7746767e-05, -1.3417545e-05),
    8: (0.0, 1.4190815e-17, -2.1748193e-03, 2.9461798e-03, -1.3266643e-02, 1.6594493e-02, -3.8961864e-03, -9.6855201e-03, 4.2654794e-03, 2.7139836e-03, -1.5792452e-03),
    9: (0.0, -2.255047e-17, -1.1520721e-04, 3.1396e-02, -5.4726015e-02, 2.6602125e-02, 1.7327203e-02, -2.2732318e-02, 4.6734449e-03, 2.4451008e-03, -9.0744968e-04),
    14: (0.0, -5.6942601e-18, -1.0764433e-02, 1.5562189e-03, 6.7916792e-03, -7.2762492e-03, -2.5603841e-04, 1.9709164e-03, -4.3760993e-04, -1.5762188e-04, 5.3601661e-05),
    15: (0.0, 0.0, -6.4014275e-03, 9.102303e-03, -1.6702846e-03, -2.849979e-03, 6.3271368e-04, 3.2466602e-04, -8.6572725e-05, -1.3418549e-05, 4.333348e-06),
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
