"""US9541735B2/example-5: miniature camera lens, 4 elements, 0.744 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.744 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.134, 2.5, (1.5438, 55.57)),  # 1
    (4.902, 2.811, None),
    (-15.401, 0.996, (1.5438, 55.57)),
    (1.052, 1.2, None),
    (2.126, 1.53, (1.6142, 25.58)),  # 5
    (6.536, 0.514, None),
    (0.0, 0.046, None),  # 7: stop
    (24.196, 0.952, (1.5346, 56.16)),
    (-0.824, 1.855, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3987, -2.061e-03, -2.307e-05, -1.11e-06, 8.778e-08, -5.933e-09, 0.0),
    3: (0.0, 4.149e-03, -4.07e-04, 1.467e-05, -1.549e-07, -2.619e-09, 3.365e-10),
    4: (-1.1, 8.604e-07, -6.471e-03, 7.255e-03, 4.529e-04, -2.496e-05, 1.957e-05),
    5: (1.45, 2.769e-07, 4.121e-03, 2.481e-03, 2.742e-03, -6.073e-04, 3.038e-05),
    6: (60.48, 1.422e-01, 1.738e-01, 3.796e-01, -1.921e+00, 3.264e+00, -9.407e-02),
    8: (0.0, -1.881e-01, -4.987e-01, -4.318e+00, -1.606e+01, 2.056e+02, 4.198e+03),
    9: (-0.8426, -2.977e-02, -7.484e-02, -3.769e-02, 6.827e-04, 2.233e-01, 0.0),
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
