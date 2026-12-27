"""US9952413B2/example-1: wide-angle lens, 7 elements, 2.44 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.44 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.1172, 1.5, (1.62299, 58.16)),  # 1
    (6.3609, 1.5657, None),
    (5.1945, 1.0, (1.61921, 63.85)),
    (1.7988, 2.5, None),
    (7.7408, 2.0, (1.7552, 27.53)),  # 5
    (-77.3187, 2.0, None),
    (0.0, 0.2, None),  # 7: stop
    (-6.622, 1.233, (2.00178, 19.32)),
    (-11.4178, 0.2, None),
    (12.1554, 2.1247, (1.59522, 67.73)),  # 10
    (-4.0777, 0.5968, None),
    (10.8866, 2.5, (1.61881, 63.85)),
    (-3.8432, 0.2043, None),
    (-4.0022, 1.0218, (1.92286, 20.88)),
    (-10.0786, 3.0222, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-4.7124836, -6.9797215e-04, -2.4087837e-04, -1.6239874e-05, 4.6097718e-06, 1.0927984e-06, -4.5383429e-09, -2.5471728e-08, 1.1012681e-09),
    4: (-1.027421136, -1.2901199e-03, -3.2590284e-05, -1.0236271e-05, -8.5665289e-06, -1.858639e-06, -1.0279228e-07, -2.4824479e-08, -3.7808581e-09),
    8: (8.9999932, 1.3983993e-04, -3.0656526e-05, -8.6517785e-05, 1.9623428e-04, 6.8792185e-05, -4.3283078e-05, 3.3125837e-05, 1.1038598e-04),
    9: (2.6827054, 2.7383483e-05, 2.0317561e-04, 1.3739705e-04, 7.2046052e-05, 1.9987841e-05, 2.9432303e-05, 1.0864921e-05, 4.4723238e-06),
    12: (-7.9723772, -7.6351514e-05, -8.5450142e-05, 1.5255919e-05, 1.0415505e-05, 2.813933e-06, 7.7898782e-07, 1.7539824e-07, 7.1702753e-08),
    13: (-1.7346783, 9.94296e-05, 5.2344454e-04, 1.3429253e-04, -1.5205173e-05, -7.9511004e-06, -1.1787152e-07, 1.8046883e-07, 1.0812656e-08),
    14: (-0.67553365, 1.63262e-03, 1.5506045e-04, 5.9771037e-05, 1.3974466e-05, 3.9283222e-06, -5.3846826e-07, -1.5374489e-07, -8.7888705e-08),
    15: (5.2989161, 2.0581332e-03, 6.6793276e-04, 8.990819e-05, -6.76054e-06, -7.9899035e-06, 4.4767828e-06, 1.0349923e-06, 7.4565929e-08),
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
