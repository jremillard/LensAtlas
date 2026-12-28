"""US8547649B2/embodiment-3: miniature camera lens, 5 elements, 5.63 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.63 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.06, None),  # 1: stop
    (2.934507, 1.251576, (1.531, 56)),
    (-3.65097, 0.057732, None),
    (-43.3973, 0.387851, (1.607, 27)),
    (3.57248, 0.77182, None),  # 5
    (-2.35536, 0.73188, (1.514, 57)),
    (-1.63916, 0.06, None),
    (-13.3022, 0.563425, (1.607, 27)),
    (-48.8062, 0.518976, None),
    (2.022648, 0.602701, (1.531, 56)),  # 10
    (1.223396, 0.542734, None),
    (0.0, 0.3, (1.5168, 64.167336)),
    (0.0, 0.726281, None),
    (0.0, 0.4, (1.5168, 64.167336)),
    (0.0, 0.048205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.79007, -3.2e-04, -6.93e-03, -8.09e-05, -1.67e-03),
    3: (1.014251, -1.208e-02, -5.79e-03, -2.2e-04, -2.7e-04),
    4: (-428.018, -1.579e-02, 4.587e-03, -9.8e-04, 8.55e-04),
    5: (-0.07654, -6.87e-03, 5.291e-03, 1.016e-03, -1.9e-04),
    6: (-1.02436, 3.291e-03, 4.976e-03, 2.467e-03, -9.62e-05),
    7: (-1.05811, 3.1569e-02, -2.48e-03, 8.12e-04, 3.43e-04),
    8: (-839.609, 6.125e-03, -5.24e-03, 1.87e-04, -3.59e-05),
    9: (404.1097, -3.2e-04, -2.58e-03, -4.13e-05, 4e-05),
    10: (-19.4234, -3.519e-02, 9.2e-04, 2.91e-04, -1.59e-05),
    11: (-6.13598, -2.203e-02, 1.276e-03, -3.48e-05, -2.4e-06),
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
