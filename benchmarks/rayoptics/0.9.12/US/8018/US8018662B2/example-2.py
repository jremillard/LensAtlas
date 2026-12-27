"""US8018662B2/example-2: miniature camera lens, 3 elements, 2.755 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.755 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.125, 0.435, (1.5247, 56.2)),
    (12.5, 0.4343, None),
    (-1.318, 0.28, (1.6142, 26)),
    (200.0, 0.3127, None),  # 5
    (0.746, 0.592, (1.5247, 56.2)),
    (1.151, 0.5, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.4379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0891465, -1.158943e-01, 5.412113e-01, -5.39887e+00, 1.603254e+01, -2.345668e+01, 0.0, 0.0),
    3: (0.0, -4.790185e-01, 2.426647e+00, -2.200582e+01, 8.918107e+01, -1.958162e+02, 1.699995e+02, 0.0),
    4: (0.0, -1.823482e+00, 9.504319e+00, -4.451214e+01, 1.418019e+02, -2.40322e+02, 1.681818e+02, 0.0),
    5: (0.0, -2.594266e+00, 1.190408e+01, -3.898828e+01, 8.625526e+01, -1.020029e+02, 5.016222e+01, 0.0),
    6: (-4.684036, -5.101275e-01, 4.956688e-01, -4.215493e-01, 2.386715e-01, -5.101631e-02, -4.402596e-02, 2.777939e-02),
    7: (-3.506741, -3.564409e-01, 2.168872e-01, -6.727847e-02, -5.373438e-02, 6.234373e-02, -2.59722e-02, 3.851417e-03),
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
