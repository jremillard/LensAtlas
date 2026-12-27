"""US8861099B2/example-5: miniature camera lens, 6 elements, 3.88 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.88 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.655, 0.446, (1.5346, 56.2)),  # 1: stop
    (46.196, 0.02, None),
    (3.129, 0.262, (1.6355, 23.9)),
    (1.657, 0.315, None),
    (-523.041, 0.396, (1.5438, 55.8)),  # 5
    (-6.32, 0.494, None),
    (-2.145, 0.729, (1.5438, 55.8)),
    (-0.898, 0.038, None),
    (-2.17, 0.329, (1.6355, 23.9)),
    (-2.779, 0.092, None),  # 10
    (7.749, 0.514, (1.5346, 56.2)),
    (1.096, 0.5, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.514, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5336, 1.656e-02, 6.433e-03, 1.373e-02, 1.355e-03),
    2: (0.0, -8.518e-03, 5.823e-02, -6.831e-03, -1.486e-02),
    3: (-9.815, -5.808e-02, 1.144e-01, -2.665e-02, -4.342e-02),
    4: (1.423, -1.371e-01, 4.496e-02, 4.462e-02, -7.843e-02),
    5: (0.0, -4.419e-02, -2.949e-02, 1.409e-03, 7.812e-02),
    6: (1.284, -3.032e-02, 2.719e-02, -5.502e-02, 5.765e-02),
    7: (-1.532, -2.683e-03, 5.644e-03, 4.117e-03, 1.675e-03),
    8: (-1.164, 1.251e-01, -9.504e-02, 4.694e-02, -8.551e-03),
    9: (0.1668, -2.86e-02, 1.693e-02, -3.905e-03, -1.162e-03),
    10: (-0.1574, -8.418e-03, 2.701e-04, 4.522e-04, 2.969e-04),
    11: (-1573.0, -4.054e-02, 6.479e-03, 2.626e-04, -7.078e-05),
    12: (-8.511, -3.726e-02, 8.19e-03, -1.343e-03, 6.621e-05),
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
