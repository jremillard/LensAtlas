"""US9036275B2/example-6: miniature camera lens, 5 elements, 3.57 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.57 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (1.555, 0.57, (1.5447, 56.2)),
    (-7.56, 0.05, None),
    (1000.0, 0.27, (1.6347, 23.9)),
    (2.506, 0.37, None),  # 5
    (3.427, 0.32, (1.6347, 23.9)),
    (3.343, 0.4, None),
    (-84.92, 0.76, (1.5447, 56.2)),
    (-1.072, 0.25, None),
    (-1.872, 0.42, (1.5305, 55.7)),  # 10
    (1.734, 0.27, None),
    (0.0, 0.25, (1.5163, 64.1)),
    (0.0, 0.377553, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.39938, -1.2568e-02, -3.2062e-02, -4.9203e-02, -8.6832e-03, -1.1797e-02, -7.2092e-02),
    3: (-18.775, -6.4618e-03, -1.1427e-01, 4.2607e-02, -6.9959e-02, -7.5511e-02, 1.2356e-01),
    4: (-30.0, 3.6362e-02, 9.5812e-02, -1.7117e-01, 5.2537e-02, 1.8428e-01, -8.3823e-02),
    5: (-8.5571, 8.1278e-02, 9.5732e-02, 3.0933e-02, -6.9323e-02, -9.1683e-02, 1.8502e-01),
    6: (-8.8698, -1.7474e-01, 5.9527e-02, 1.8891e-02, -4.812e-02, 7.2968e-02, -5.0146e-02),
    7: (-30.0, -8.3587e-02, -1.5216e-02, 1.1033e-02, 1.8902e-02, 4.8781e-03, -7.1767e-03),
    8: (30.0, -4.0714e-02, 4.2493e-02, -3.6558e-02, -3.2573e-03, 1.0522e-02, -2.2728e-03),
    9: (-3.7698, -2.5817e-02, 5.8619e-02, -2.0652e-02, -8.1155e-04, 1.4427e-03, -1.7503e-04),
    10: (-8.5287, -6.0026e-02, 1.8154e-02, 3.5971e-04, -4.0624e-04, -3.6965e-06, 4.7691e-06),
    11: (-11.337, -6.0468e-02, 1.8493e-02, -4.2647e-03, 3.8345e-04, -1.3223e-05, 9.7759e-07),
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
