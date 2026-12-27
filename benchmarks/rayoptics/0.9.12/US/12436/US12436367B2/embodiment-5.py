"""US12436367B2/embodiment-5: wide-angle lens, 6 elements, 3.17 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.17 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.101, None),  # 1: stop
    (2.2395, 0.85, (1.545, 56.1)),
    (-4.3261, 0.032, None),
    (0.0, -0.002, None),
    (18.536, 0.2, (1.669, 19.5)),  # 5
    (3.0143, 0.233, None),
    (2.6438, 0.235, (1.566, 37.4)),
    (2.6766, 0.312, None),
    (-2.8277, 0.458, (1.544, 56)),
    (-2.8347, 0.03, None),  # 10
    (1.4544, 0.369, (1.544, 56)),
    (7.9876, 0.333, None),
    (2.976, 0.3, (1.534, 56)),
    (0.9534, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (2.47415, -8.171961903e-02, 1.167840032e-01, -6.10781559e-01, 9.529908578e-01, -1.065875322e-01, -1.399079726e+00, 1.096029509e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-98.0989, -2.307386721e-02, -4.26488829e-01, -5.485794692e-02, 2.399750283e+00, -3.843312491e+00, 2.047613454e+00, -1.68114312e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-56.1073, 1.790521523e-01, -4.450837362e-01, -3.81681573e-01, 2.71393263e+00, -3.414207928e+00, 1.405759461e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-21.4489, 6.600904259e-02, 3.331864974e-01, -1.471253129e+00, 2.605765668e+00, -2.151941608e+00, 6.98387574e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-9.96958, -2.480088788e-01, 1.750415855e-02, -2.20020953e-01, 1.927469953e+00, -4.591828573e+00, 4.611581282e+00, -1.769334001e+00, 1.130757559e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.222738, -1.265850866e-01, -4.48128304e-01, 1.081782736e+00, -1.743238791e+00, 2.274706504e+00, -2.399019103e+00, 1.570904783e+00, -4.165047902e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.55866, 2.30927217e-01, 6.765928341e-02, -1.464096218e+00, 3.101157906e+00, -3.172278354e+00, 1.368739855e+00, 1.809962848e-01, -3.471881523e-01, 8.000141001e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.474022, -2.138873243e-01, 1.039513057e-01, 1.228665629e+00, -5.741224072e+00, 1.264442741e+01, -1.651295765e+01, 1.355506262e+01, -7.02726672e+00, 2.22652173e+00, -3.929950521e-01, 2.958522507e-02, 0.0, 0.0, 0.0),
    11: (-1.00166, -6.296528009e-03, -2.110569992e-01, -1.376128681e-01, 4.193824398e-01, -3.254034876e-01, 8.45014215e-02, 2.888896783e-02, -2.66920829e-02, 7.767899285e-03, -1.053114451e-03, 5.613753926e-05, 0.0, 0.0, 0.0),
    12: (-5.88405, 6.650911303e-01, -1.531413503e+00, 1.726221845e+00, -1.382668885e+00, 8.708092859e-01, -4.249446831e-01, 1.528649736e-01, -3.874049077e-02, 6.626228197e-03, -7.212615377e-04, 4.478102549e-05, -1.198974605e-06, 0.0, 0.0),
    13: (-1.03996, -3.493608945e-01, -2.333100367e-01, 6.089862606e-01, -4.968273208e-01, 2.792852805e-01, -1.428803281e-01, 6.656779022e-02, -2.464072342e-02, 6.652787527e-03, -1.264136384e-03, 1.643451577e-04, -1.3925235e-05, 6.935466839e-07, -1.541360749e-08),
    14: (-1.04458, -7.100409988e-01, 6.820566361e-01, -5.995812875e-01, 5.114976285e-01, -3.659223402e-01, 1.977706452e-01, -7.856350063e-02, 2.286685335e-02, -4.857479892e-03, 7.430676369e-04, -7.955403602e-05, 5.645987708e-06, -2.381902649e-07, 4.514561298e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
