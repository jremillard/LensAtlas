"""US10551597B2/embodiment-2: camera lens, 6 elements, 6.08 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.08 / 1.67

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.66, 1.033, (1.5, 66)),  # 1
    (3.4, 4.029, None),
    (-3.61, 1.866, (1.88, 35)),
    (-4.88, 0.157, None),
    (0.0, 0.181, None),  # 5: stop
    (12.3, 1.645, (1.51, 78)),
    (-9.62, 0.972, None),
    (5.88, 2.449, (1.79, 58)),
    (14.89, 0.415, (1.94, 22)),
    (4.16, 0.726, None),  # 10
    (6.32, 2.735, (1.67, 56)),
    (-50.27, 3.609, None),
    (0.0, 0.8, (1.52, 54.5)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.191, -3.827e-04, -2.211e-05, -1.24e-05, 3.623e-07),
    12: (-173.83, -1.402e-06, -1.023e-04, -2.825e-06, -2.334e-07),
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
