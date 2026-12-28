"""US10842360B2/example-3: camera lens, 10 elements, 1.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 60.0
STOP = 8
EPD = 1.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (2.9263, 0.4, 1.81078),  # 1
    (1.2054, 0.9796, None),
    (-7.3704, 0.6415, 1.83932),
    (1.6853, 0.6453, 1.81264),
    (-6.9478, 0.21, None),  # 5
    (0.0, 0.3005, 1.523),
    (0.0, 0.035, None),
    (0.0, 0.0, None),  # 8: stop
    (0.0, 0.4131, 1.65425),
    (-164.0304, 1.1016, None),  # 10
    (-20.1282, 0.2365, 1.86784),
    (5.5162, 1.7651, 1.82017),
    (-3.6175, 0.088, None),
    (7.2261, 1.1525, 1.77621),
    (-2.9888, 0.9805, 1.83945),  # 15
    (-10.9452, 0.1, None),
    (4.2852, 1.5047, 1.51825),
    (-4.8107, 1.1924, 1.93429),
    (19.3003, 0.6302, None),
    (0.0, 0.5, 1.51825),  # 20
    (0.0, 0.4, 1.507),
    (0.0, 0.0221, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.000465442077, 5.52805689e-03, 2.95541293e-03, -6.30538863e-05),
    2: (-0.0198036726, 7.87414302e-03, -1.01405214e-02, 1.35815047e-02),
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
