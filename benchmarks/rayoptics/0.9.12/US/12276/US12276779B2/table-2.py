"""US12276779B2/table-2: wide-angle lens, 8 elements, 2.868 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.868 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.819722, 0.602392, (1.901, 37.05)),  # 1
    (2.854768, 2.138819, None),
    (-5.726532, 1.070475, (1.693, 53.2)),
    (363.784943, 1.14669, None),
    (-12.38521, 0.910028, (2.001, 25.44)),  # 5
    (-4.731318, 0.152955, None),
    (0.0, 0.569157, None),  # 7: stop
    (-5.067608, 1.030129, (1.456, 90.27)),
    (-3.008328, 0.458779, None),
    (7.910199, 1.489988, (1.593, 68.53)),  # 10
    (-6.313031, 0.231864, None),
    (-11.756423, 0.44996, (1.762, 26.61)),
    (2.950239, 1.924232, (1.593, 68.53)),
    (26.757152, 0.684653, None),
    (8.172556, 1.639889, (1.497, 81.52)),  # 15
    (-20.0, 0.953293, None),
    (0.0, 0.5, (1.517, 64.21)),
    (0.0, 2.046704, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-4.217173, 1.706092e-02, -1.780814e-03, 1.102268e-04, -3.870196e-06, 0.0),
    4: (49.999997, 2.889048e-02, 2.977625e-04, 1.560866e-04, 3.308395e-05, 0.0),
    10: (5.665537, 6.620032e-05, 2.293509e-04, -5.538413e-05, 9.671675e-06, -6.115581e-07),
    11: (-2.123293, 1.972482e-03, 3.127328e-04, -5.462441e-05, 1.138465e-05, -5.986376e-07),
    15: (3.029134, -7.157074e-04, 2.398514e-05, -4.390625e-06, -5.317827e-07, 1.658888e-08),
    16: (4.095426, 7.276872e-04, 1.101406e-05, 1.165218e-05, -1.917691e-06, 5.258389e-08),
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
