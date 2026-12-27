"""US10295799B2/example-12: camera lens, 4 elements, 6.68 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.68 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.6913, 2.6, (1.90366, 31.31)),  # 1
    (0.0, 0.45, None),
    (-5.5642, 0.83, (1.6336, 23.61)),
    (4.0654, 0.5, None),
    (0.0, 0.5, None),  # 5: stop
    (-13.0359, 2.2167, (1.53114, 55.44)),
    (-6.7842, 0.1, None),
    (2.868, 3.0, (1.53114, 55.44)),
    (0.0, 1.2, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 2.4398, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 1.7217507e-02, -5.8682325e-02, 1.1373986e-01, -1.1320657e-01, 5.7544946e-02, -1.1839906e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -1.6043525e-02, 5.0504212e-02, -1.3232249e-01, 1.3400484e-01, -6.6601322e-02, 8.2667145e-03, 6.7153208e-04, 7.7424426e-04, 3.7833671e-04, -1.4561425e-06, -5.6211589e-05, -5.4419047e-05, -1.9668222e-04, 9.6127817e-05, -1.8305285e-05, -2.0204082e-05, 1.5979814e-05, -1.7745003e-06),
    7: (-1.0, -1.0640996e-01, 3.9070752e-02, -1.8395045e-02, 2.1155696e-02, -1.4474219e-02, 3.0742957e-03, 2.4774994e-05, 2.46319e-05, -1.1431849e-06, -7.8943347e-06, -1.3698634e-06, -1.6397874e-06, -1.2692899e-07, -2.297522e-07, 2.6834493e-07, 9.5957292e-09, -9.6671586e-09, -6.194442e-09),
    8: (0.1600226, -9.319464e-02, 6.7001106e-03, 3.2184216e-02, -1.9215208e-02, 2.382939e-03, 3.2757586e-04, 6.1895039e-05, -8.5637772e-07, -1.9073726e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
