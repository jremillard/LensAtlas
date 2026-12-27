"""US7420609B2/example-2: miniature camera lens, 3 elements, 3.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.711, 0.9, (1.5318, 56)),  # 1
    (9.269, 0.25, None),
    (0.0, 0.46, None),  # 3: stop
    (-1.167, 0.98, (1.5318, 56)),
    (-0.748, 0.1, None),  # 5
    (26.83, 0.65, (1.583, 30)),
    (1.453, 1.485046, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.39466, -1.2079e-02, -1.2057e-02, 1.0097e-02, -1.313e-02, -1.3131e-03),
    2: (-5.0161, -2.1126e-02, -2.2793e-03, -8.4925e-02, 8.1561e-02, -2.0674e-02),
    4: (-0.11669, -8.9955e-02, -4.2579e-01, 4.545e-01, -3.4676e-02, -1.9504e-12),
    5: (-2.9889, -3.228e-01, 2.5266e-01, -1.9425e-01, 7.7611e-02, 6.3548e-03),
    6: (100.0, -8.857e-02, 5.4138e-02, -1.1331e-02, -6.029e-04, 2.8396e-04),
    7: (-1.61, -8.8969e-02, 2.4322e-02, -3.9028e-03, 3.0577e-04, -4.0629e-05),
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
