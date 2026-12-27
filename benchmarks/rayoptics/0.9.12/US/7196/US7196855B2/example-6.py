"""US7196855B2/example-6: miniature camera lens, 3 elements, 4.298 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.298 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.433, 1.12, (1.58313, 59.4)),  # 1: stop
    (-14.773, 0.74, None),
    (-1.224, 0.8, (1.607, 27)),
    (-2.926, 0.1, None),
    (1.473, 1.18, (1.525, 56)),  # 5
    (2.263, 0.47, None),
    (0.0, 0.3, (1.51633, 64.1)),
    (0.0, 0.2, None),
    (0.0, 0.45, (1.51633, 64.1)),
    (0.0, 0.508385, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.47631, -5.88427e-02, -1.0149e-01, 3.2943e-01, -6.5699e-01, 0.0),
    2: (-49.973, -3.98723e-02, -8.65969e-02, 5.89891e-02, -5.34386e-02, 0.0),
    3: (-6.30911, -1.5762e-01, 3.95791e-02, -9.27235e-02, 1.10077e-02, -7.06172e-03),
    4: (1.87037, 6.88364e-03, 1.45143e-02, -3.81261e-03, 1.49218e-03, 2.61317e-04),
    5: (-5.33572, -1.05776e-02, 3.5347e-04, 2.38176e-04, -2.25288e-06, -7.62576e-06),
    6: (-4.81074, -3.27214e-02, 6.34048e-03, -1.53677e-03, 2.48125e-04, -1.77393e-05),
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
