"""US8558939B2/example-5: miniature camera lens, 3 elements, 3.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 3.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1
    (0.0, -0.23, None),  # 2: stop
    (1.103, 0.78, (1.5691, 71.3)),
    (1.907, 0.52, None),
    (-20.461, 0.35, (1.8136, 25.7)),  # 5
    (-46.751, 0.54, None),
    (4.723, 0.68, (1.5831, 59.4)),
    (2.568, 0.18, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.1, None),  # 10
    (0.0, 0.5, (1.4714, 65.2)),
    (0.0, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.21269, 2.5354e-02, 5.1217e-02, -5.9367e-02, 1.6671e-01, -5.4421e-02, -5.0297e-02, 0.0),
    4: (5.3183, 3.8866e-02, -1.6114e-01, 5.5595e-01, 1.5889e-02, -3.3486e+00, 6.0251e+00, 0.0),
    5: (22.604, -1.3724e-01, 1.0528e-01, -3.022e-01, 7.5871e-02, -8.2806e-01, 2.2983e+00, -1.9669e+00),
    6: (-20.092, -1.0906e-01, 9.8257e-02, -6.1897e-02, -3.6697e-02, -1.0376e-03, 9.2352e-02, -5.1148e-02),
    7: (-28.171, -1.7472e-01, 4.0236e-02, 1.9907e-03, 2.6041e-03, -2.6347e-04, -5.3847e-04, 9.3487e-05),
    8: (-7.2818, -1.0993e-01, 2.6273e-02, -1.1106e-02, 2.1326e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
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
