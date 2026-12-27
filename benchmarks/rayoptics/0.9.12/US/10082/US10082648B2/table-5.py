"""US10082648B2/table-5: camera lens, 6 elements, 6.26 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.26 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.91, 4.123, (1.58313, 59.5)),  # 1
    (2.86, 3.109, None),
    (-11.725, 3.5, (1.8208, 42.7)),
    (-7.355, -0.425, None),
    (0.0, 2.951, None),  # 5: stop
    (17.159, 2.352, (1.55032, 75.5)),
    (-19.003, 1.61, None),
    (75.691, 1.0, (1.92119, 24)),
    (6.818, 3.602, (1.7725, 49.6)),
    (-16.803, 0.307, None),  # 10
    (6.239, 2.48, (1.55332, 71.7)),
    (8.264, 3.16, None),
    (0.0, 1.9, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -7.68189e-04, -2.77245e-05, 9.23786e-07, -7.66657e-09),
    2: (-1.0, -1.49875e-03, -8.09204e-05, 1.7264e-07, 5.18399e-07),
    3: (-1.0, -1.72566e-03, -1.07195e-04, 2.37421e-06, -3.39708e-07),
    4: (-1.0, -8.83476e-04, -7.55926e-06, -2.28436e-06, 1.33515e-07),
    12: (0.0, -4.13067e-04, 2.47787e-05, -1.66662e-06, 3.17848e-08),
    13: (0.0, -8.9109e-04, 5.73049e-05, -3.97714e-06, 9.353e-08),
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
