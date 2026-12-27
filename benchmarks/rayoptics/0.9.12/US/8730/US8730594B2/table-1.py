"""US8730594B2/table-1: miniature camera lens, 4 elements, 4.39 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.375232, 0.645017, (1.52512, 56.2669)),  # 1: stop
    (-6.06052, 0.04, None),
    (-10.8074, 0.3, (1.61422, 25.5765)),
    (2.654898, 0.78429, None),
    (-1.55531, 0.692462, (1.544135, 55.9763)),  # 5
    (-1.02748, 0.076694, None),
    (-800.0, 0.763843, (1.52512, 56.2669)),
    (1.878875, 0.5, None),
    (0.0, 0.3, (1.516798, 64.1983)),
    (0.0, 0.852534, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.64e-03, -4.01e-03, -1.0776e-01, 2.04907e-01, -2.4302e-01, 0.0, 0.0),
    2: (0.0, 1.45123e-01, -4.1024e-01, 1.41955e-01, 3.1407e-01, -4.2716e-01, 0.0, 0.0),
    3: (0.0, 2.26098e-01, -4.7153e-01, 3.22264e-01, 2.65614e-01, -6.8757e-01, 0.0, 0.0),
    4: (6.006, 1.17334e-01, -7.92e-02, -5.889e-02, 4.34044e-01, -3.1768e-01, 0.0, 0.0),
    5: (0.0, -2.188e-02, -1.6725e-01, 1.29352e-01, 6.4207e-02, -3.881e-02, 0.0, 0.0),
    6: (-0.68783, 1.03207e-01, -1.0095e-01, 7.2328e-02, 9.919e-03, -1.616e-02, 0.0, 0.0),
    7: (0.0, -1.0929e-01, 8.5317e-02, -3.104e-02, 4.488e-03, 6.34e-04, -3.6e-04, 4.16e-05),
    8: (-12.101, -8.65e-02, 4.3088e-02, -1.89e-02, 5.45e-03, -9.5e-04, 8.89e-05, -3.6e-06),
    10: (0.141955, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
