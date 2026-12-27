"""US12710621B2/embodiment-8: wide-angle lens, 4 elements, 1.6 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.6 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.025, None),  # 1: stop
    (0.7521, 0.184, (1.497, 81.6)),
    (1.9766, 0.075, None),
    (0.0, 0.107, None),
    (-2.7017, 0.117, (1.669, 19.5)),  # 5
    (-6.4047, 0.058, None),
    (-4.5349, 0.204, (1.544, 56)),
    (-1.5857, 0.096, None),
    (0.0, 0.406, None),
    (0.645, 0.411, (1.534, 56)),  # 10
    (0.5214, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0434407, -4.97358905e-01, 3.61286284e+01, -1.293234e+03, 2.82920624e+04, -3.71567078e+05, 2.81732688e+06, -1.11914299e+07, 1.76302782e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (1.34708, 8.22021473e-01, -5.47568094e+01, 1.93151038e+03, -4.45066533e+04, 6.36918187e+05, -5.43841625e+06, 2.51429822e+07, -4.81445701e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.51751, -1.62456908e+00, 1.12163979e+02, -6.22560189e+03, 1.82395833e+05, -3.34399349e+06, 3.97585286e+07, -3.05875468e+08, 1.46611866e+09, -3.96746453e+09, 4.61454136e+09, 0.0, 0.0, 0.0),
    6: (26.6934, 1.57222562e+00, -3.94857477e+01, 3.44254478e+02, -3.49954511e+03, 8.16625247e+04, -1.43115719e+06, 1.43219952e+07, -8.42890456e+07, 2.91221755e+08, -5.4657203e+08, 4.29139099e+08, 0.0, 0.0),
    7: (27.7568, 4.29365314e+00, -1.84202972e+02, 4.41069618e+03, -6.77718194e+04, 6.98103216e+05, -4.90050782e+06, 2.34233253e+07, -7.47844703e+07, 1.5219545e+08, -1.7811291e+08, 9.1021424e+07, 0.0, 0.0),
    8: (1.5824, -1.02562413e+00, -1.79558529e+00, -1.11974239e+02, 6.27882414e+03, -1.13727179e+05, 1.16964728e+06, -7.73021158e+06, 3.43498711e+07, -1.03833416e+08, 2.10657561e+08, -2.74437975e+08, 2.07349532e+08, -6.90272692e+07),
    10: (-3.64787, -1.62616368e+00, 7.73173917e+00, -3.36127592e+01, 8.9623022e+01, -1.51926572e+02, 1.72694534e+02, -1.34962308e+02, 7.27294235e+01, -2.6550557e+01, 6.26908217e+00, -8.63896768e-01, 5.27699598e-02, 0.0),
    11: (-1.15927, -2.07286651e+00, 5.30625991e+00, -1.23892883e+01, 2.37942373e+01, -3.60788883e+01, 4.14027402e+01, -3.48099684e+01, 2.09909553e+01, -8.90352302e+00, 2.58178711e+00, -4.86049389e-01, 5.34521231e-02, -2.60371592e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
