"""US8941930B2/example-4: miniature camera lens, 3 elements, 1.85 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.85 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.263, 0.379, (1.5351, 56.1)),  # 1: stop
    (-45.882, 0.344, None),
    (-0.765, 0.258, (1.5351, 56.1)),
    (-0.833, 0.273, None),
    (0.777, 0.558, (1.5351, 56.1)),  # 5
    (0.596, 0.3, None),
    (0.0, 0.21, (1.5163, 64.1)),
    (0.0, 0.194, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.53, 1.523e+00, -9.771e+00, 2.63e+01, 9.158e+01, -5.637e+02, 0.0, 0.0),
    2: (0.0, -2.611e-01, 2.934e+00, -3.516e+01, 1.444e+02, -2.798e+02, 0.0, 0.0),
    3: (-2.055, -1.796e-01, -3.095e+01, 3.744e+02, -2.302e+03, 8.123e+03, -1.578e+04, 1.322e+04),
    4: (0.0, -2.285e+00, 1.334e+01, -6.756e+01, 2.465e+02, -3.452e+02, -2.311e+02, 7.899e+02),
    5: (-17.63, -8.76e-01, 2.492e+00, -4.864e+00, 5.28e+00, -1.898e+00, -9.251e-01, 0.0),
    6: (-6.056, -4.947e-01, 9.539e-01, -1.063e+00, 2.89e-01, 4.546e-01, -3.897e-01, 8.271e-02),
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
