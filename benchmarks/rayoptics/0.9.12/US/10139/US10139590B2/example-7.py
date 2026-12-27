"""US10139590B2/example-7: miniature camera lens, 6 elements, 6.544 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.544 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-16.25375, 0.84, (1.58913, 61.13)),  # 1
    (5.41263, 1.55, None),
    (0.0, 3.034, (1.53156, 55.12)),
    (-7.13249, 1.402, None),
    (0.0, 0.336, None),  # 5: stop
    (10.34211, 3.4, (1.755, 52.32)),
    (-10.30211, 0.281, None),
    (15.90013, 0.933, (1.6336, 23.61)),
    (4.38936, 1.0, None),
    (8.9512, 3.234, (1.53156, 55.12)),  # 10
    (-8.15072, 0.393, None),
    (-193.72976, 1.948, (1.6336, 23.61)),
    (9.98584, 0.3, None),
    (0.0, 0.9, (1.5168, 64.2)),
    (0.0, 2.957, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 0.0, -9.4248005e-04, -1.3408173e-03, 1.4605185e-03, -5.0789806e-04, -1.3214264e-04, 1.2818292e-04, -1.0813382e-05, -1.0276394e-05, 1.9419087e-06, 3.5989264e-07, -9.3558896e-08, -4.6786019e-09, 1.57209e-09),
    4: (-4.3442831, -1.9485093e-19, -1.9334993e-03, -1.8204178e-04, -8.3738261e-06, 7.8766054e-05, -1.0559127e-05, -6.8575916e-06, 1.4168443e-06, 2.4618983e-07, -6.1382387e-08, -3.7044375e-09, 1.1719841e-09, 1.7132468e-11, -9.1971462e-12),
    8: (-5.9877727, 1.5162084e-18, -8.7473058e-03, -1.1118407e-03, 1.3171626e-03, -1.2855224e-04, -3.0038134e-05, 3.3843451e-05, -1.1500216e-05, -2.2882798e-06, 1.1306288e-06, 8.6712675e-08, -4.5987116e-08, -1.4157776e-09, 7.0575194e-10),
    9: (-0.19698429, -6.1379449e-19, -1.1093043e-02, -2.1839606e-03, 1.8956476e-03, 4.1392467e-04, -4.8333158e-04, 1.6115353e-05, 9.0185015e-05, -1.7910024e-05, -7.0803925e-06, 1.7412286e-06, 2.5391064e-07, -5.8527889e-08, -1.8089283e-09),
    10: (0.1694738, 7.528457e-18, 2.8755291e-03, 9.91038e-04, -3.956774e-03, 2.6395809e-03, 4.7507419e-05, -6.8823865e-04, 1.8547075e-04, 4.9994684e-05, -2.2948286e-05, -1.3849393e-06, 1.1601673e-06, -5.6169536e-09, -1.9463837e-08),
    11: (-5.8177726, 1.668254e-18, 3.6719046e-03, -3.0988439e-04, -1.0944062e-03, 1.5193198e-04, 1.5263605e-04, -1.1853238e-05, -1.1332813e-05, 4.6153077e-07, 4.6114378e-07, -9.2506034e-09, -9.6912519e-09, 7.5129298e-11, 8.2510123e-11),
    12: (0.6217576, 0.0, -2.7136385e-03, 1.5457626e-03, -3.2230646e-03, 9.78655e-04, 3.1319524e-04, -2.5199091e-04, 3.0082405e-05, 2.2270456e-05, -6.6987925e-06, -8.6591207e-07, 4.0890731e-07, 1.2782284e-08, -8.6474326e-09),
    13: (-1.48625921, 5.5781354e-19, -2.7204546e-03, -1.7192082e-03, 1.0721644e-03, -3.6057869e-04, -3.593741e-05, 9.7647934e-05, -2.2083153e-05, -4.4726772e-06, 1.5886012e-06, 1.381721e-07, -5.7913737e-08, -1.6340606e-09, 8.044351e-10),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
