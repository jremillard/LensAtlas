"""US9952413B2/example-4: wide-angle lens, 7 elements, 2.42 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.42 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.3083, 1.5, (1.72916, 54.67)),  # 1
    (7.5879, 2.5, None),
    (5.4101, 1.0429, (1.53112, 55.3)),
    (1.7596, 2.5, None),
    (7.5182, 2.0, (1.84666, 23.78)),  # 5
    (-240.5982, 2.0, None),
    (0.0, 0.2, None),  # 7: stop
    (-6.3769, 1.0, (1.6336, 23.61)),
    (76.2318, 0.2, None),
    (8.003, 2.0, (1.59522, 67.73)),  # 10
    (-4.6752, 0.2, None),
    (6.6741, 2.5, (1.53112, 55.3)),
    (-3.1301, 0.2, None),
    (-3.3771, 0.9, (1.6336, 23.61)),
    (-10.7684, 3.0704, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-4.8241269, -1.0044432e-03, -2.6668562e-04, -2.4704942e-05, 4.7137355e-06, 1.2433618e-06, 8.9977975e-09, -2.4374234e-08, 4.1544918e-10),
    4: (-1.051470598, -8.7797957e-04, -5.2602647e-05, -1.1377757e-05, -8.4757849e-06, -1.9228245e-06, -8.1517736e-08, -2.5064098e-08, -4.0068956e-09),
    8: (8.6944368, 4.0106047e-05, -1.2853033e-04, -1.1181143e-04, 1.6709921e-04, 6.9909242e-05, -4.5633625e-05, 3.6913088e-05, 1.1850902e-04),
    9: (-0.69712548, -1.8703055e-05, 2.1969524e-04, 1.3676257e-04, 7.201618e-05, 2.0364301e-05, 3.3911345e-05, 1.0236245e-05, 6.9421706e-06),
    12: (0.1693812, -2.4998187e-04, -6.9176242e-05, 3.5861943e-05, 1.3856065e-05, 2.9546402e-06, 7.3207527e-07, 1.5994114e-07, -6.0645847e-09),
    13: (-1.80047087, -1.8312155e-04, 4.9434286e-04, 1.3444871e-04, -1.597761e-05, -7.6691613e-06, -1.2141923e-07, 2.3658218e-07, 3.8068046e-08),
    14: (-0.63934764, 2.0239831e-03, 2.3426808e-04, 5.8407226e-05, 1.4163457e-05, 3.8963531e-06, -5.319998e-07, -2.4530953e-07, -9.0460133e-08),
    15: (-11.000002, 1.8672425e-03, 6.7574155e-04, 9.0121767e-05, -6.6751039e-06, -7.9580218e-06, 4.5129527e-06, 1.018237e-06, 7.4609098e-08),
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
