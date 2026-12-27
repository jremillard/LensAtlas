"""US7486328B2/example-2: miniature camera lens, 3 elements, 4.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.242, 0.88, (1.5318, 56)),  # 1
    (2.225, 0.16, None),
    (0.0, 0.77, None),  # 3: stop
    (-1.048, 0.97, (1.5318, 56)),
    (-0.799, 0.1, None),  # 5
    (-6.598, 0.92, (1.583, 30)),
    (2.518, 0.4, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.787049, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.39778, -1.0606e-02, -1.9175e-02, 2.7306e-02, -2.3816e-02, -2.3855e-03),
    2: (8.12693, -3.5169e-02, 2.4396e-01, -9.711e-01, 1.5342e+00, 0.0),
    4: (0.12011, -8.2323e-02, 6.5929e-02, 1.9905e-01, -5.2337e-01, 0.0),
    5: (-2.84738, -2.2769e-01, 1.8732e-01, -9.9226e-02, 2.7805e-02, -5.2996e-03),
    6: (-50.0, 4.7658e-02, -1.5115e-02, 2.918e-03, -3.2491e-04, 1.271e-05),
    7: (-41.6841, -4.9815e-02, 1.3458e-02, -1.9904e-03, 1.5795e-04, -7.8031e-06),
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
