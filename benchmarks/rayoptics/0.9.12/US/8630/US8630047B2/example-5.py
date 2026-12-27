"""US8630047B2/example-5: miniature camera lens, 3 elements, 2.84 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.84 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.059, 0.52, (1.5251, 56)),
    (3.484, 0.423, None),
    (-3.712, 0.288, (1.6142, 26)),
    (18.543, 0.325, None),  # 5
    (1.297, 0.695, (1.5251, 56)),
    (1.645, 0.1, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.666, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.122e-02, -2.467e-01, 7.469e-01, -1.056e+00, 0.0, 0.0, 0.0),
    3: (0.0, -1.157e-02, -3.989e-01, 1.022e+00, -2.821e+00, 2.338e+00, -2.634e+00, 0.0),
    4: (0.0, -7.859e-01, -2.902e-01, 1.432e+01, -7.735e+01, 1.697e+02, -1.317e+02, -1.662e+01),
    5: (0.0, -1.218e+00, 2.868e+00, -3.68e+00, -8.028e-01, 9.477e+00, -7.365e+00, 6.498e-01),
    6: (-8.395, -4.092e-01, 1.125e-01, -5.61e-02, 4.718e-03, 2.809e-03, 1.501e-02, 6.365e-03),
    7: (0.0, -3.518e-01, 8.036e-02, 1.547e-02, -3.412e-02, -1.808e-03, 1.073e-02, -3.154e-03),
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
