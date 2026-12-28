"""US10295799B2/example-4: miniature camera lens, 4 elements, 6.78 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.78 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.288, 2.6, (1.90366, 31.31)),  # 1
    (0.0, 0.45, None),
    (-4.8799, 0.83, (1.6336, 23.61)),
    (4.2783, 0.3, None),
    (0.0, 0.7, None),  # 5: stop
    (-8.5, 1.8127, (1.53114, 55.44)),
    (-6.2631, 0.1, None),
    (2.9096, 1.2114, (1.53114, 55.44)),
    (-32.612, 2.4, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 2.3369, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.6606304e-02, -7.2569772e-02, 1.1887319e-01, -1.1252237e-01, 5.7943644e-02, -1.2590385e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -3.0179864e-03, 3.3417701e-02, -1.2701962e-01, 1.3576726e-01, -6.6294702e-02, 8.168947e-03, 4.4178354e-04, 5.913999e-04, 2.623024e-04, 3.1570659e-06, -3.7577069e-05, -1.1006883e-05, -3.1368581e-05, 1.6472401e-05, -1.9494613e-05, 3.3024902e-06, 3.8789834e-06, -1.6481849e-06),
    7: (-1.0, -1.013514e-01, 3.4954952e-02, -2.1418564e-02, 2.27019e-02, -1.4245146e-02, 3.1177004e-03, 1.8329509e-05, 9.2408016e-06, -9.5310594e-06, -1.0313521e-05, -1.4400728e-06, -1.2707981e-06, 1.2661399e-07, -1.1979228e-08, 2.9959221e-07, 2.0489221e-08, -1.6193511e-08, -6.3189583e-09),
    8: (0.1600226, -8.955128e-02, 4.4378129e-04, 2.9572726e-02, -1.775783e-02, 2.3549737e-03, 2.9073776e-04, 5.2295361e-05, -1.659799e-06, -1.814895e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -3.7473811e-03, -1.6376081e-03, 8.4881609e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
