"""US7821725B2/example-1: camera lens, 4 elements, 2.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.932, 0.25, (1.513, 55)),  # 1
    (0.0, 0.3, (1.47, 65)),  # 2: stop
    (0.0, 0.11, (1.572, 35)),
    (1.813, 0.95, None),
    (2.19, 0.19, (1.572, 35)),  # 5
    (0.0, 0.3, (1.47, 65)),
    (0.0, 0.23, (1.572, 35)),
    (1.732, 0.2, None),
    (0.0, 0.5, (1.5163, 64)),
    (0.0, 0.23, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.096957, 4.1805e-02, -8.9339e-02, 5.2932e-01, 0.0, 0.0, 0.0, 0.0),
    4: (8.553, 1.3231e-01, -1.1205e+00, 7.7847e+00, -1.6966e+01, 0.0, 0.0, 0.0),
    5: (-43.973, 1.4086e-01, -6.5644e-01, 8.5453e-01, -5.742e-01, 1.5055e-01, 1.0404e-03, -8.2412e-04),
    8: (-13.068, 2.8672e-02, -1.4556e-01, 6.8155e-02, -4.1885e-03, -9.3538e-03, 2.6924e-03, -1.094e-04),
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
