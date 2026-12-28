"""US10107993B2/example-4: wide-angle lens, 5 elements, 0.66 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.66 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.954, 0.9, (1.95375, 32.32)),  # 1
    (3.918, 3.5, None),
    (40.928, 1.85, (1.5255, 55.2)),
    (1.425, 1.55, None),
    (5.713, 2.38, (1.61441, 25.11)),  # 5
    (-4.529, 2.36, None),
    (0.0, 0.2, None),  # 7: stop
    (3.045, 1.77, (1.5255, 55.2)),
    (-0.98, 0.2, None),
    (-1.619, 0.9, (1.61441, 25.11)),  # 10
    (-5.056, 0.7, None),
    (0.0, 0.4, (1.54429, 69.85)),
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.36409e-02, -2.04312e-03, 1.14184e-04, -2.4e-06),
    4: (-0.797, 9.92391e-03, -8.90064e-03, 1.1138e-03, -6.56583e-05),
    5: (0.0, 6.66084e-03, 9.36028e-04, -1.01318e-04, 0.0),
    6: (0.0, 1.23106e-02, -7.37941e-04, 2.55699e-05, 0.0),
    8: (0.0, -5.55503e-02, -7.88071e-03, -4.02901e-02, 0.0),
    9: (-0.623, 9.79481e-02, -1.29617e-02, -7.49687e-03, 0.0),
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
