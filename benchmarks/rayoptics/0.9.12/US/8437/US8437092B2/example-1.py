"""US8437092B2/example-1: miniature camera lens, 5 elements, 3.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.567, 0.597, (1.531, 56)),  # 1: stop
    (7.004, 0.22, None),
    (8.844, 0.868, (1.531, 56)),
    (-2.099, 0.05, None),
    (-57.908, 0.508, (1.632, 23)),  # 5
    (2.275, 0.548, None),
    (-17.797, 0.931, (1.807, 40.9)),
    (-1.69, 0.477, None),
    (-1.045, 0.5, (1.531, 56)),
    (-1100.0, 0.1, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.69, -1.421e-02, -1.72e-03, 1.6e-03, 1.09e-03),
    2: (10.0, -4.29e-03, -3.09e-04, 2.17e-02, -7.21e-03),
    3: (-1.339, -4.4e-02, -3.46e-02, 2.94e-02, -3.66e-02),
    4: (-1.765, -3.926e-02, -2.36e-02, 1.1e-02, -1.16e-02),
    5: (-10.0, -5.17e-02, 3.13e-02, -1.09e-02, 4.61e-03),
    6: (-0.0137, -5.64e-02, 3.26e-02, -1.59e-02, 5.48e-03),
    7: (10.0, -1.88e-02, 1.27e-02, -1.1e-02, -2.14e-04),
    8: (-4.062, -4.64e-02, 2.98e-02, -1.47e-02, 1.72e-03),
    9: (-1.339, 1.81e-01, -1.16e-01, 3.04e-02, -3.52e-03),
    10: (10.0, 4.07e-02, -2.456e-02, 4.05e-03, -3.13e-04),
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
