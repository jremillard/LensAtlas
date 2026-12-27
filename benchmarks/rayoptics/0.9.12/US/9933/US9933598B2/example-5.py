"""US9933598B2/example-5: wide-angle lens, 6 elements, 2.87 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.87 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (228.2584, 1.0, (1.804, 46.58)),  # 1
    (3.8429, 1.6335, None),
    (-10.0651, 2.2, (1.53112, 55.3)),
    (-55.1329, 0.8532, None),
    (-166666.6667, 2.4357, (1.804, 46.58)),  # 5
    (-5.8233, 1.7783, None),
    (0.0, 1.8288, None),  # 7: stop
    (-9.4408, 0.9789, (1.63367, 23.82)),
    (-10.4372, 0.13, None),
    (3.5426, 2.4, (1.53112, 55.3)),  # 10
    (-2.8572, 0.13, None),
    (-5.1, 1.2327, (1.92286, 18.9)),
    (26.322, 3.5023, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (0.0, -1.7347279e-18, 9.0547914e-03, 2.3712507e-04, -2.4194279e-04, -6.795036e-05, 6.8335375e-06, 7.7545917e-06, -1.2260121e-06),
    4: (0.0, 0.0, 8.7727822e-03, 2.7184851e-03, -1.4752149e-03, 3.1084942e-04, 1.4291042e-05, -1.9178495e-05, 5.2616458e-08),
    8: (0.0, 1.2133643e-17, 1.6689016e-02, -8.3507744e-03, 1.0649061e-02, -7.5817871e-03, 1.6441056e-03, 6.4836626e-04, -3.3088937e-04),
    9: (0.0, 8.8338318e-18, -7.4345497e-03, 2.2118965e-02, -1.0000354e-02, -1.4720831e-03, 2.6487029e-03, -3.0285049e-04, -1.9471899e-04),
    10: (0.0, -1.1875349e-17, -1.8729974e-02, 1.1709718e-02, 2.2596119e-03, -5.7716912e-03, 1.6597222e-03, 4.8183095e-04, -2.1900226e-04),
    11: (0.0, -5.3033494e-17, 3.1831774e-02, -6.1531221e-02, 7.0890522e-02, -3.3821948e-02, 1.4126421e-03, 4.1692269e-03, -9.9495484e-04),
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
