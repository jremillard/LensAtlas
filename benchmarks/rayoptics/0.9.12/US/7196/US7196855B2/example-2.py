"""US7196855B2/example-2: miniature camera lens, 3 elements, 3.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.935, 1.24, (1.497, 56)),  # 1: stop
    (-1.927, 0.42, None),
    (-0.886, 0.82, (1.583, 30)),
    (-2.596, 0.2, None),
    (1.217, 1.0, (1.497, 56)),  # 5
    (2.107, 1.607277, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.7943, -1.4869e-02, -1.0811e-02, -2.8303e-02, 1.0732e-02, 0.0),
    2: (1.2219, 4.6746e-02, 1.7599e-02, -5.4338e-02, 2.5193e-02, 0.0),
    3: (-3.4812, -2.3751e-02, 7.9632e-02, -5.7217e-02, -8.2616e-03, 1.4117e-02),
    4: (-1.3161, 3.5093e-02, 1.5006e-02, -2.4508e-03, -2.475e-03, 1.027e-03),
    5: (-3.675, 1.5979e-02, -1.1979e-02, 1.0441e-03, -1.2424e-04, -8.4e-06),
    6: (-1.0422, -2.3963e-02, 3.5702e-04, -3.254e-03, 8.9657e-04, -7.7167e-05),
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
