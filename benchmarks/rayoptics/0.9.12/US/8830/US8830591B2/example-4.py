"""US8830591B2/example-4: miniature camera lens, 4 elements, 1 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 111.969
STOP = 1  # not given in the patent
EPD = 1 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.0016, 0.1009, (1.58501, 61.7)),  # 1: stop
    (0.5787, 0.2779, None),
    (1.9382, 0.4956, (1.57421, 41.1)),
    (-1.0781, 0.7728, None),
    (-3.1975, 0.4024, (1.58104, 61.9)),  # 5
    (-0.8773, 1.614, None),
    (1.4241, 0.4035, (1.53114, 55.4)),
    (0.0, 0.0403, None),
    (0.0, 0.1412, (1.52308, 58.6)),
    (0.0, 0.019248, None),  # 10
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-0.949565, 1.4139e-01, -2.72e-02, -1.1274e-01, -1.0553e-01, -1.9233e-02, 1.0842e-01, 2.3831e-01, 3.2002e-01, 2.9844e-01, 1.7211e-01, -1.5675e-01, -5.5723e-01, -1.1044e+00, -1.3435e+00, -1.3903e+00, -4.7866e-01, 1.2454e+00, 3.9468e+00),
    2: (-0.9967846, 7.8592e-02, 1.3589e-02, -1.3719e-02, -1.8213e-02, -4.499e-02, -1.0215e-01, -1.8928e-01, -3.1578e-01, -4.3609e-01, -5.3714e-01, -5.27e-01, -4.2967e-01, -1.7885e-01, 1.9798e-01, 6.9973e-01, 1.3627e+00, 1.901e+00, 2.1759e+00),
    3: (-0.910052, 2.1576e-02, -1.0805e-01, 1.6563e-02, 3.512e-01, 7.2079e-01, 8.7087e-01, 5.4015e-01, -3.6295e-01, -1.5952e+00, -2.6429e+00, -3.0352e+00, -2.6985e+00, -1.6815e+00, -2.3513e-01, 1.4968e+00, 3.297e+00, 4.9268e+00, 6.3609e+00),
    4: (-0.952234, 4.5737e-02, -2.3734e-02, -8.5447e-03, 3.3409e-01, 6.4388e-01, 4.6059e-01, -2.8213e-02, -2.0188e-01, 1.1332e-01, 6.3612e-01, 1.0675e+00, 1.0887e+00, 6.6992e-01, -2.5211e-01, -1.5152e+00, -2.9952e+00, -4.478e+00, -5.4259e+00),
    5: (-115.23, -5.0928e-02, 8.2093e-02, 1.9139e-01, 2.8028e-01, 3.3835e-01, 3.492e-01, 2.4232e-01, 6.215e-02, -2.7962e-01, -5.5445e-01, -8.1833e-01, -5.6355e-01, -1.4285e-01, 5.6397e-01, 9.1798e-01, 8.9975e-01, 6.8076e-02, -2.022e+00),
    6: (-1.03983, 6.7605e-03, 7.6635e-02, 1.4281e-01, 1.9503e-01, 1.9507e-01, 1.6863e-01, 1.0126e-01, 1.0264e-01, 1.6369e-01, 4.9772e-01, 8.9156e-01, 1.3289e+00, 1.2559e+00, 7.2358e-01, -5.3776e-01, -2.2612e+00, -4.4947e+00, -7.3205e+00),
    7: (-0.948456, 0.0, -1.7354e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
