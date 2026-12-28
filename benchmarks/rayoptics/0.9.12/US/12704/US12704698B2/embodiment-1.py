"""US12704698B2/embodiment-1: wide-angle lens, 5 elements, 4 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 4 / 1.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.248, 1.297, (1.545, 56.003)),  # 1
    (2.471, 3.755, None),
    (-300.0, 2.961, (1.64, 23.529)),
    (-9.674, 0.695, None),
    (0.0, 0.063, None),  # 5: stop
    (10.309, 2.935, (1.545, 56.003)),
    (-7.855, 0.849, None),
    (-14.219, 1.801, (1.661, 20.373)),
    (5.61, 0.119, None),
    (6.701, 4.332, (1.729, 54.041)),  # 10
    (-6.873, 1.0, None),
    (0.0, 0.4, (1.517, 64.167)),
    (0.0, 4.737, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.0266e-03, 1.783e-05, -1.8691e-07, 8.0147e-10, -1.7266e-13),
    2: (-0.60885, 2.092e-04, -2.4521e-05, -4.1889e-06, -3.7876e-08, 7.9668e-09),
    3: (0.0, 3.9984e-04, 4.5908e-05, -6.5752e-06, 6.5072e-07, 4.2775e-09),
    4: (0.0, 2.1563e-03, -1.396e-04, 4.8768e-06, 5.6426e-07, 5.8054e-09),
    6: (0.0, 2.9131e-03, -2.4005e-04, 1.8024e-05, -7.871e-07, 3.0279e-10),
    7: (0.0, -1.4172e-03, -8.0451e-05, 1.296e-05, -6.6557e-07, 9.0201e-10),
    8: (0.0, -5.1725e-03, -7.2652e-05, 3.5759e-06, 5.7384e-08, 2.3549e-09),
    9: (0.0, -3.8068e-03, 8.6679e-05, -1.9849e-06, 1.0863e-08, 2.1047e-10),
    10: (0.0, -1.6058e-03, 1.7445e-05, 3.0821e-07, -1.0736e-08, 2.5915e-11),
    11: (0.0, 6.3988e-04, 2.1635e-06, 1.3236e-06, -1.354e-08, -4.9893e-11),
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
