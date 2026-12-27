"""US8861099B2/example-4: miniature camera lens, 6 elements, 3.07 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.07 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.662, 0.381, (1.5346, 56.2)),  # 1: stop
    (41.707, 0.022, None),
    (2.729, 0.254, (1.6355, 23.9)),
    (1.756, 0.3, None),
    (-9.263, 0.392, (1.5438, 55.8)),  # 5
    (-4.231, 0.236, None),
    (-2.867, 0.762, (1.5438, 55.8)),
    (-1.006, 0.045, None),
    (-1.962, 0.3, (1.6355, 23.9)),
    (-2.495, 0.052, None),  # 10
    (3.965, 0.472, (1.5346, 56.2)),
    (1.236, 0.5, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.365, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.6287, 1.553e-02, -3.064e-02, -2.019e-02, 4.296e-02),
    2: (0.0, -4.017e-02, 5.553e-02, -1.564e-01, -1.848e-01),
    3: (-8.206, -6.487e-02, 1.051e-01, -4.76e-02, -2.197e-01),
    4: (1.613, -8.779e-02, 1.183e-02, 3.013e-02, -3.821e-02),
    5: (0.0, -7.345e-02, -4.623e-02, 4.608e-02, 1.44e-01),
    6: (0.9088, -4.23e-02, 4.671e-02, -5.657e-02, 5.686e-02),
    7: (-7.126, 1.41e-02, -3.512e-04, 8.811e-03, -5.76e-03),
    8: (-0.9449, 1.018e-01, -7.723e-02, 4.907e-02, -8.899e-03),
    9: (0.5314, -2.14e-02, 1.063e-02, 2.237e-03, 2.17e-04),
    10: (-1.043, 1.871e-03, 4.767e-04, -4.322e-04, 1.879e-04),
    11: (-16.94, -4.537e-02, 6.303e-03, 2.992e-04, -6.298e-05),
    12: (-5.062, -4.149e-02, 8.943e-03, -1.296e-03, 6.832e-05),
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
