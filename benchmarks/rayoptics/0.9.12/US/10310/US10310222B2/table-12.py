"""US10310222B2/table-12: miniature camera lens, 6 elements, 4 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3951, None),  # 1
    (0.0, -0.3951, None),  # 2: stop
    (2.1756, 0.6544, (1.545, 56)),
    (5.6999, 0.3229, None),
    (3.3679, 0.254, (1.64, 23.5)),  # 5
    (1.7398, 0.1, None),
    (2.8649, 0.6055, (1.545, 56)),
    (23.5583, 0.31, None),
    (-17.2738, 0.5743, (1.545, 56)),
    (6.8186, 0.1, None),  # 10
    (1.4008, 0.4636, (1.545, 56)),
    (3.8035, 0.4723, None),
    (1.7499, 0.4732, (1.545, 56)),
    (1.1282, 0.3099, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.6, None),
    (0.0, -0.000359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 8.25223e-04, -2.99609e-03, 1.71973e-02, -2.19341e-02, 1.36537e-02, -3.29595e-03, 0.0, 0.0, 0.0),
    4: (0.0, -3.20105e-02, 1.77708e-02, 5.96848e-03, -2.41576e-02, 1.83625e-02, -5.66392e-03, 0.0, 0.0, 0.0),
    5: (0.0, -2.27371e-01, 1.50516e-01, -7.09038e-02, 5.67661e-03, 9.22668e-03, -4.7232e-03, 0.0, 0.0, 0.0),
    6: (0.0, -2.47448e-01, 1.6961e-01, -9.69671e-02, 3.22901e-02, -6.77602e-03, 2.57212e-04, 0.0, 0.0, 0.0),
    7: (0.0, -2.23168e-02, -9.22651e-03, 1.9283e-03, 4.78187e-04, -3.74586e-03, 1.04105e-03, 0.0, 0.0, 0.0),
    8: (0.0, -8.5273e-03, 2.3249e-02, -4.2622e-02, 2.6141e-02, -1.24657e-02, 2.65686e-03, 0.0, 0.0, 0.0),
    9: (0.0, -5.59557e-02, 9.97637e-02, -1.37635e-01, 1.24323e-01, -6.95136e-02, 2.16548e-02, -2.98219e-03, 6.54872e-05, 0.0),
    10: (0.0, -3.61595e-01, 3.28701e-01, -2.617e-01, 1.7764e-01, -9.19553e-02, 3.35442e-02, -7.25386e-03, 6.7025e-04, 0.0),
    11: (-1.0, -1.46903e-01, 1.11619e-01, -1.06318e-01, 4.50646e-02, -6.39219e-03, -1.42573e-03, 5.56361e-04, -4.7257e-05, 0.0),
    12: (0.0, 1.45204e-01, -1.11738e-01, 5.16617e-03, 2.29024e-02, -1.21388e-02, 2.93462e-03, -3.52166e-04, 1.67609e-05, 1.19759e-08),
    13: (-1.0, -3.03107e-01, 8.28582e-02, 2.9258e-02, -3.59895e-02, 1.5359e-02, -3.62246e-03, 4.94594e-04, -3.66706e-05, 1.14499e-06),
    14: (-1.0, -3.39529e-01, 1.78823e-01, -7.30192e-02, 2.13374e-02, -4.44491e-03, 6.67665e-04, -7.01913e-05, 4.59102e-06, -1.37488e-07),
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
