"""US7196855B2/example-1: miniature camera lens, 3 elements, 3.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.052, 1.24, (1.5304, 56)),  # 1: stop
    (-2.078, 0.41, None),
    (-0.892, 0.82, (1.583, 30)),
    (-2.639, 0.2, None),
    (1.28, 1.0, (1.5304, 56)),  # 5
    (2.15, 1.617449, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.6816, -1.0491e-02, -3.5682e-02, 2.3898e-02, -3.9391e-02, 0.0),
    2: (1.1166, 1.6224e-02, 1.9824e-02, -5.5354e-02, 1.7107e-02, 0.0),
    3: (-3.2715, -2.7322e-02, 7.3636e-02, -5.9771e-02, -7.7937e-03, 1.5014e-02),
    4: (-1.1677, 3.5006e-02, 1.5424e-02, -2.1565e-03, -2.6532e-03, 1.1001e-03),
    5: (-3.847, 1.4719e-02, -1.2455e-02, 9.7271e-04, -1.1216e-04, 4.4541e-06),
    6: (-1.2236, -2.3884e-02, 5.3684e-04, -3.213e-03, 9.0104e-04, -7.7247e-05),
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
