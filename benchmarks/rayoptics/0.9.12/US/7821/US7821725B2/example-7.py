"""US7821725B2/example-7: camera lens, 4 elements, 2.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.8972, 0.23, (1.509, 57)),  # 1
    (0.0, 0.32, (1.47, 65)),  # 2: stop
    (0.0, 0.17, (1.59, 30)),
    (1.7366, 0.9, None),
    (2.9346, 0.16, (1.57, 32)),  # 5
    (0.0, 0.3, (1.47, 65)),
    (0.0, 0.25, (1.571, 35)),
    (2.0535, 0.2, None),
    (0.0, 0.5, (1.5163, 64)),
    (0.0, 0.23, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.33501, -9.9711e-02, 1.1986e+00, -1.3543e+01, 7.4034e+01, -1.9965e+02, 2.08e+02, 0.0),
    4: (4.5625, 8.7911e-02, 8.1083e-01, 9.2733e-01, -3.5398e+01, 2.0752e+02, -3.5034e+02, 0.0),
    5: (-30.0, 1.3309e-02, -6.172e-01, 1.0949e+00, -9.587e-01, 4.2392e-01, -9.6215e-02, 1.4963e-02),
    8: (-3.5072, -6.9375e-02, -1.0731e-01, 7.9785e-02, -1.0276e-02, -1.0272e-02, 3.6958e-03, -3.2844e-04),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
