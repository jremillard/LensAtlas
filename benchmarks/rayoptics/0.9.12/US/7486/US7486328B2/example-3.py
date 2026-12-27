"""US7486328B2/example-3: miniature camera lens, 3 elements, 4.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.381, 0.81, (1.5318, 56)),  # 1
    (3.554, 0.12, None),
    (0.0, 0.81, None),  # 3: stop
    (-1.17, 0.78, (1.5318, 56)),
    (-1.001, 0.1, None),  # 5
    (20.774, 0.83, (1.583, 30)),
    (2.514, 0.2, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.1, None),
    (0.0, 0.41, (1.51633, 64.1)),  # 10
    (0.0, 0.542301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.67367, 3.2732e-02, 2.5328e-02, 3.8474e-02, -5.8957e-02, 4.3374e-02),
    2: (-1.8211, 6.6061e-03, 1.6858e-01, -2.4869e-01, 2.089e-01, 0.0),
    4: (-0.65333, -6.1183e-02, -2.8052e-01, 5.1501e-01, -4.7375e-01, 0.0),
    5: (-2.0322, -2.7314e-02, 1.3116e-02, -6.4362e-02, 7.952e-02, -2.3834e-02),
    6: (-3.1221, -1.3397e-02, 2.3937e-03, -1.0023e-03, 4.0079e-04, -4.5838e-05),
    7: (-18.323, -7.1356e-02, 2.3212e-02, -6.5192e-03, 8.6438e-04, -3.8382e-05),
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
