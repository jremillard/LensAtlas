"""US9952413B2/example-6: wide-angle lens, 7 elements, 2.46 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.46 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.2005, 1.0, (1.816, 46.62)),  # 1
    (5.9754, 1.5, None),
    (7.3833, 1.0, (1.53112, 55.3)),
    (1.8756, 2.2606, None),
    (8.735, 2.0, (1.85896, 22.73)),  # 5
    (-25.2841, 1.5787, None),
    (0.0, 0.274, None),  # 7: stop
    (-7.8559, 1.0234, (1.6336, 23.61)),
    (27.5694, 0.2164, None),
    (6.7556, 2.0, (1.497, 81.54)),  # 10
    (-4.2283, 0.2, None),
    (6.0473, 2.5, (1.53112, 55.3)),
    (-3.5191, 0.2, None),
    (-3.8187, 1.1869, (1.6336, 23.61)),
    (-12.6788, 2.9906, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-6.5305621, -8.4646498e-04, -2.5100297e-04, -1.7652703e-05, 5.3890583e-06, 1.3767037e-06, 1.3462629e-08, -2.1684486e-08, -1.746769e-09),
    4: (-0.951699026, -8.2709511e-04, 3.1730317e-05, -7.4905079e-05, -1.532274e-05, -5.3460712e-06, -2.3587148e-07, -4.020299e-08, -1.555652e-08),
    8: (9.000009, 2.1595875e-05, -1.0542749e-03, -2.1792729e-04, 1.3512313e-04, 4.3930471e-05, -5.7804423e-05, 2.9202184e-05, 1.4474383e-04),
    9: (-11.000007, -3.2409291e-05, 3.8794639e-04, 1.5043462e-04, 7.5618995e-05, 2.0598268e-05, 3.3399394e-05, 1.1300927e-05, 1.1233867e-05),
    12: (-0.35824915, -1.7408877e-04, -1.3080292e-04, 4.7484607e-05, 2.7021768e-05, 6.2329434e-06, 1.2385005e-06, 3.5138252e-07, -7.669652e-09),
    13: (-1.96475665, -1.0073427e-04, 4.7469575e-04, 1.2782115e-04, -2.1140822e-05, -7.6331465e-06, 1.1756974e-07, 3.5204681e-07, 7.4443179e-08),
    14: (-0.24748971, 2.0198839e-03, 2.8664523e-04, 6.1269918e-05, 1.6457645e-05, 4.3179942e-06, -5.3947515e-07, -4.514075e-07, -2.7680701e-07),
    15: (-9.0493004, 2.28922e-03, 8.493286e-04, 1.2650208e-04, 8.8191634e-06, -6.8755062e-06, 6.1588468e-06, 1.092628e-06, 8.4048687e-08),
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
