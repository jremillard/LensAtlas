"""US7196855B2/example-4: miniature camera lens, 3 elements, 4.451 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.451 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.796, 1.5, (1.5304, 56)),  # 1: stop
    (-2.602, 0.51, None),
    (-1.115, 1.0, (1.583, 30)),
    (-3.299, 0.25, None),
    (1.592, 1.2, (1.5304, 56)),  # 5
    (2.698, 2.076025, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.7034, -6.3582e-03, -1.2005e-02, 4.6051e-03, -5.78e-03, 0.0),
    2: (1.4401, 7.6501e-03, 6.6607e-03, -1.1452e-02, 2.3315e-03, 0.0),
    3: (-3.2788, -1.4018e-02, 2.3991e-02, -1.2591e-02, -1.0571e-03, 1.2895e-03),
    4: (-1.8023, 1.818e-02, 5.0794e-03, -4.4435e-04, -3.5516e-04, 9.4022e-05),
    5: (-3.8573, 7.5242e-03, -4.0947e-03, 1.9966e-04, -1.5656e-05, 5.3691e-07),
    6: (-1.2933, -1.2226e-02, 1.8232e-04, -6.7207e-04, 1.2108e-04, -6.7354e-06),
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
