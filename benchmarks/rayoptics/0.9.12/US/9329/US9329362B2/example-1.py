"""US9329362B2/example-1: camera lens, 11 elements, 23.71 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 23.71 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.18, 1.5, (1.92286, 20.9)),  # 1
    (23.57, 15.2, None),
    (45.21, 3.55, (1.883, 40.8)),
    (-120.4, 0.3, None),
    (21.6, 4.15, (1.883, 40.8)),  # 5
    (131.0, 1.21, (1.48749, 70.2)),
    (16.45, 2.24, None),
    (50.14, 1.4, (1.58313, 59.5)),
    (27.77, 3.49, None),
    (0.0, 7.16, None),  # 10: stop
    (-9.043, 1.3, (1.8061, 40.7)),
    (-11.72, 0.15, None),
    (186.9, 5.22, (1.883, 40.8)),
    (-13.53, 1.22, (1.8081, 22.8)),
    (88.27, 5.21, (1.883, 40.8)),  # 15
    (-21.82, 1.0, None),
    (665.4, 3.15, (1.497, 81.6)),
    (-37.66, 1.21, (1.6727, 32.1)),
    (124.9, 10.0, None),
    (0.0, 2.8, (1.5168, 64.2)),  # 20
    (0.0, 3.542187, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 8.8657152e-05, -6.9461047e-05, -1.6846379e-06, 3.4045787e-06, 2.4802865e-06, -1.8470155e-06, 3.8669115e-07, 9.3593405e-09, -1.5785841e-08, 1.8266379e-09, 1.3548276e-10, -4.1663721e-11, 1.4705013e-12, 2.9651895e-13, -2.6470811e-14, -2.6711679e-16, 1.0417649e-16, -3.2262424e-18),
    9: (-1.0, -1.7964702e-04, 2.1184487e-04, -2.0128175e-04, 9.1493026e-05, -1.8876341e-05, -7.5690311e-07, 1.201507e-06, -1.8089335e-07, -1.4496566e-08, 6.3911776e-09, -2.8942203e-10, -8.362015e-11, 9.2415725e-12, 3.2554144e-13, -8.5018383e-14, 1.5598631e-15, 2.7388814e-16, -1.1804992e-17),
    11: (-1.0, 3.3011939e-04, 4.0248958e-06, 3.5023244e-05, 5.8298688e-05, -2.8949301e-05, 5.6302173e-07, 3.0292236e-06, -7.2911416e-07, -3.4146252e-08, 3.4124384e-08, -2.9036243e-09, -5.1469176e-10, 9.1574265e-11, 8.7369816e-13, -9.4537976e-13, 3.5863177e-14, 3.1382126e-15, -1.8835785e-16),
    12: (-1.0, 5.7030623e-04, -1.7378335e-04, 1.4004636e-04, 3.7630099e-05, -3.9903923e-05, 1.0044095e-05, 2.5474873e-07, -5.9452307e-07, 9.1716911e-08, 5.6348979e-09, -2.9943568e-09, 2.1484568e-10, 2.5777228e-11, -4.8269646e-12, 1.3921545e-13, 2.274029e-14, -2.0876011e-15, 5.3965007e-17),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
