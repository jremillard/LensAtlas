"""US10274699B1/embodiment-1: miniature camera lens, 6 elements, 4.274 mm, f/5.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.274 / 5.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.793, None),  # 1: stop
    (2.539, 0.605, (1.5297, 64.15)),
    (3.476, 0.087, None),
    (2.341, 0.405, (1.706466, 70)),
    (4.153, 0.348, None),  # 5
    (-42.369, 0.381, (1.657616, 26.25)),
    (-41.412, 0.16, None),
    (-2.709, 0.756, (1.512826, 70)),
    (-1.672, 0.114, None),
    (-4.718, 0.381, (1.625325, 25)),  # 10
    (-6.4, 0.271, None),
    (2.15, 0.733, (1.708435, 33.95)),
    (1.306, 0.645, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.619, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.1479e-01, -1.7223086e-02),
    3: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -5.8335e+00, -9.1614204e-02),
    4: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -5.4889e+00, -9.843309e-03),
    5: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.2462e+01, -4.8447741e-02),
    6: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.3459e+03, -7.7768049e-02),
    7: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.1019e+03, -2.8626384e-02),
    8: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.4181e+00, 1.4914821e-02),
    9: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.6229e-01, -8.3933e-04),
    10: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.0092e+01, 7.5977411e-02),
    11: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.5165e+01, -1.0224782e-01),
    12: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -3.0201e+01, -1.0224782e-01),
    13: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -8.1027e+00, -1.366457e-01),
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
