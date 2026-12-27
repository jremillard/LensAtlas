"""US10082648B2/table-21: camera lens, 6 elements, 6.26 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.26 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.661, 3.869, (1.58313, 59.5)),  # 1
    (2.445, 3.918, None),
    (-8.553, 2.5, (1.88202, 37.2)),
    (-7.324, 0.34, None),
    (0.0, 3.569, None),  # 5: stop
    (25.08, 4.1, (1.55032, 75.5)),
    (-10.986, 0.138, None),
    (15.231, 1.0, (1.92286, 20.9)),
    (6.525, 3.734, (1.7725, 49.6)),
    (28.103, 0.1, None),  # 10
    (8.654, 3.665, (1.55032, 75.5)),
    (123.416, 1.0, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 2.434, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -3.47741e-04, -1.38749e-05, -1.44077e-06, 7.07668e-08, -1.15489e-09, 6.76641e-12),
    2: (-1.0, 2.34139e-04, -1.57714e-04, -1.79401e-05, 2.77809e-06, -1.31636e-07, 2.61888e-09),
    3: (-1.0, -8.50683e-04, -1.57785e-04, 2.1792e-05, -2.65296e-06, 1.86141e-07, -5.8514e-09),
    4: (-1.0, -6.84008e-04, -8.48713e-06, -2.46909e-08, -8.37064e-08, 1.25123e-08, -5.52069e-10),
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
