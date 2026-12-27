"""US9250420B2/embodiment-7: miniature camera lens, 5 elements, 2.09 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.09 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.002, None),  # 1: stop
    (4.263, 0.403, (1.535, 55.7)),
    (-2.443, 0.09, None),
    (-2.905, 0.33, (1.544, 55.9)),
    (-0.783, 0.03, None),  # 5
    (-1.039, 0.2, (1.64, 23.3)),
    (19.399, 0.184, None),
    (-0.989, 0.598, (1.544, 55.9)),
    (-0.566, 0.03, None),
    (0.969, 0.32, (1.64, 23.3)),  # 10
    (0.556, 0.6, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.1, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.339, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.279, -7.7783e-02, -1.0279e+00, 3.3431e+00, -9.2796e+00, -5.8941e+00, 3.3383e-11, 3.9887e-12),
    3: (-1.529, -4.8219e-01, -8.2134e-01, -1.4642e+00, 2.7774e+00, -1.6654e+00, 2.1612e-11, 3.1665e-12),
    4: (1.0, -2.9345e-01, -8.0467e-01, -5.945e+00, 1.0354e+01, 1.3747e+00, -3.0894e+00, -1.7388e-12),
    5: (-19.975, -3.5167e-01, -3.2704e+00, 2.6889e+01, -1.2814e+02, 3.1989e+02, -3.8998e+02, 1.8214e+02),
    6: (-53.22, -7.5073e-01, -2.676e-01, 4.7539e-01, -1.2689e+00, 5.9837e+00, -5.1797e+00, 2.0127e-13),
    7: (-90.0, -3.5543e-01, 3.7727e-01, -1.3865e+00, 2.6887e+00, -2.2353e+00, 6.7481e-01, -3.1189e-12),
    8: (-2.2436, -5.8688e-01, 5.0585e+00, -1.9797e+01, 4.4535e+01, -5.4711e+01, 3.4631e+01, -8.9304e+00),
    9: (-1.358, 8.2889e-02, 2.2661e-01, -9.4389e-01, -8.4399e-01, 5.4078e+00, -5.3097e+00, 1.5615e+00),
    10: (-17.989, 6.1296e-01, -1.3601e+00, 1.4047e+00, -7.9088e-01, 2.0313e-01, 1.6846e-04, -7.6132e-03),
    11: (-5.7414, 2.8246e-01, -7.2813e-01, 8.0828e-01, -5.2239e-01, 1.9872e-01, -4.1246e-02, 3.5808e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
