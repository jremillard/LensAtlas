"""US10842360B2/example-2: camera lens, 10 elements, 1.451 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 60.0
STOP = 8
EPD = 1.451 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (3.2321, 0.4171, 1.88815),  # 1
    (1.2533, 0.8296, None),
    (-9.4906, 0.6585, 1.88815),
    (5.6876, 0.6453, 1.81264),
    (-7.4996, 0.81862, None),  # 5
    (0.0, 0.3, 1.523),
    (0.0, 0.0381, None),
    (0.0, 0.0, None),  # 8: stop
    (0.0, 0.4172, 1.65425),
    (-24.891, 0.54828, None),  # 10
    (-15.0, 0.4, 1.85694),
    (2.8146, 1.0659, 1.82017),
    (-3.1609, 0.088, None),
    (10.5207, 1.0119, 1.69401),
    (4.2838, 1.2275, 1.85646),  # 15
    (-9.3472, 0.1, None),
    (5.6938, 0.8964, 1.6052),
    (-3.0462, 0.7121, 1.86784),
    (17.1028, 1.1554, None),
    (0.0, 0.5, 1.51825),  # 20
    (0.0, 0.4, 1.507),
    (0.0, 0.0045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.00208993267, 9.74800028e-03, 9.85707847e-04, -5.13568231e-05),
    2: (-0.00335531252, 7.48405269e-03, -1.062833e-04, 4.94990559e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
