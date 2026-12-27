"""US8437092B2/example-2: miniature camera lens, 5 elements, 3.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.92 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.683, 0.465, (1.531, 56)),  # 1: stop
    (6.069, 0.26, None),
    (4.307, 0.746, (1.531, 56)),
    (-2.951, 0.05, None),
    (5.465, 0.613, (1.632, 23)),  # 5
    (1.808, 0.499, None),
    (74.074, 1.117, (1.531, 56)),
    (-1.08, 0.45, None),
    (-0.873, 0.5, (1.531, 56)),
    (-1100.0, 0.1, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.455, -2.43e-02, -9.73e-03, 1.04e-02, -3.36e-03),
    2: (-11.0, -3.1e-02, -1.07e-02, 2.83e-02, -1.29e-02),
    3: (2.473, -3.44e-02, -3.29e-02, 3.25e-02, -2.76e-02),
    4: (-4.21, -3.21e-02, -1.96e-02, 1.07e-02, -1.09e-02),
    5: (-11.0, -4.82e-02, 2.05e-02, -7.3e-03, 3.55e-03),
    6: (-1.439, -6.67e-02, 2.52e-02, -9.94e-03, 3.69e-03),
    7: (9.0, -4.01e-02, 2.81e-02, -2.72e-02, 4.82e-03),
    8: (-4.056, -4.947e-02, 3.05e-02, -1.96e-02, 3.13e-03),
    9: (-3.744, 1.39e-01, -1.27e-01, 4.06e-02, -5.15e-03),
    10: (-11.0, 5.09e-02, -2.97e-02, 5.22e-03, -3.83e-04),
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
