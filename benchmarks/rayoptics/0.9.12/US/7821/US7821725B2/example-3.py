"""US7821725B2/example-3: camera lens, 4 elements, 2.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.919, 0.27, (1.54, 41)),  # 1
    (0.0, 0.32, (1.47, 65)),  # 2: stop
    (0.0, 0.05, (1.58, 29)),
    (1.549, 0.84, None),
    (3.274, 0.08, (1.58, 29)),  # 5
    (0.0, 0.37, (1.47, 65)),
    (0.0, 0.29, (1.58, 29)),
    (2.952, 0.2, None),
    (0.0, 0.5, (1.5163, 64)),
    (0.0, 0.36, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.32759, -7.2183e-02, 1.5957e+00, -1.5717e+01, 7.4514e+01, -1.8079e+02, 1.8174e+02),
    4: (5.3153, 3.1496e-02, 7.4374e-01, 1.9502e-01, -3.4868e+01, 1.9812e+02, -3.3836e+02),
    5: (-30.0, -3.7043e-02, -4.8338e-01, 9.9285e-01, -9.8344e-01, 4.0932e-01, -3.8158e-02),
    8: (-1.6307, -6.0525e-02, -1.2847e-01, 8.9333e-02, -1.0019e-02, -1.278e-02, 3.604e-03),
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
