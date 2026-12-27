"""US9507127B2/example-23: camera lens, 7 elements, 4.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.9741, 0.9, (1.7725, 49.6)),  # 1
    (4.5328, 2.2, None),
    (68.7766, 2.8999, (1.9037, 31.3)),
    (-14.8812, 0.2497, None),
    (22.8806, 2.0, (1.5316, 55.5)),  # 5
    (-9.6486, 0.2, None),
    (0.0, 0.7498, None),  # 7: stop
    (-7.1168, 1.0001, (1.6335, 23.6)),
    (16.1226, 0.6, None),
    (80.6488, 3.0, (1.5316, 55.5)),  # 10
    (-5.8923, 0.1072, None),
    (5.8806, 3.75, (1.618, 63.3)),
    (-8.8513, 0.9025, None),
    (-4.9121, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.3499, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0, 1.3421626e-04, -8.0860083e-04, 1.3499613e-03, -2.7415173e-04, 1.2332607e-06, 7.3377169e-06, 0.0, 0.0, 0.0),
    6: (0.0, 3.3134245e-03, 4.6827087e-03, 6.5996414e-04, -2.7402194e-04, 5.7525391e-05, -2.1410289e-05, 0.0, 0.0, 0.0),
    8: (0.0, 1.0800831e-02, 1.0393327e-02, -2.6599076e-03, 1.2000222e-04, -8.9992234e-05, -1.5226181e-05, 1.9045593e-06, 0.0, 0.0),
    9: (0.0, 2.0123379e-02, -5.1529673e-03, 3.4352523e-03, -4.2668625e-04, -2.4318213e-05, -1.0019977e-05, 0.0, 0.0, 0.0),
    10: (0.0, 5.1623525e-03, 1.6503112e-03, -4.077861e-03, 1.484318e-03, 1.0208083e-03, -4.5662131e-04, -7.6888809e-05, 6.3289655e-05, -8.4938625e-06),
    11: (0.0, -5.1947139e-03, 4.2061642e-03, -2.0339947e-03, 6.7475444e-04, -4.6555276e-04, 1.4330343e-04, 4.7558816e-05, -3.433226e-05, 4.995413e-06),
    14: (-3.1798927, -2.2058279e-03, -2.6804717e-03, -1.3195433e-03, 3.5054433e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
