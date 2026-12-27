"""US8427759B2/example-2: miniature camera lens, 3 elements, 2.845 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.845 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (0.9, 0.43, (1.5247, 56.2)),
    (4.74, 0.185, None),
    (-1.78, 0.32, (1.6142, 26)),
    (15.96, 0.43, None),  # 5
    (1.3, 0.67, (1.5247, 56.2)),
    (2.13, 0.35, None),
    (0.0, 0.3, (1.51633, 64.2)),
    (0.0, 0.6208, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.013885, -1.331635e-01, 7.683254e-02, -1.386429e+00, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -9.391646e-02, 1.435346e+00, -3.848211e+00, 0.0, 0.0, 0.0, 0.0),
    4: (1.896196, -5.575749e-01, 3.882751e+00, -1.57724e+01, 4.975935e+01, -1.26872e+02, 0.0, 0.0),
    5: (0.0, -5.792134e-01, 3.832462e+00, -1.006235e+01, 1.788974e+01, -1.464777e+01, 0.0, 0.0),
    6: (-0.2812535, -4.68772e-01, 2.145791e-01, 5.335429e-03, -5.10389e-02, -1.924959e-02, 1.989603e-02, -2.036795e-03),
    7: (0.0, -2.036252e-01, 3.404486e-03, 1.593126e-02, 1.467323e-03, -4.172784e-03, 0.0, 0.0),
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
