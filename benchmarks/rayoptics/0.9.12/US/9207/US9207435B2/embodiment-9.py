"""US9207435B2/embodiment-9: miniature camera lens, 5 elements, 3.59 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.59 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.283, None),  # 1: stop
    (1.309, 0.499, (1.543, 56.5)),
    (13.624, 0.057, None),
    (11.877, 0.2, (1.639, 23.5)),
    (2.458, 0.439, None),  # 5
    (17.666, 0.321, (1.543, 56.5)),
    (66.553, 0.463, None),
    (9.22, 0.482, (1.543, 56.5)),
    (31.023, 0.13, None),
    (1.829, 0.78, (1.535, 55.7)),  # 10
    (1.159, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.266, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10326, -1.2596e-02, 1.3045e-01, -4.0347e-01, 5.7896e-01, -2.4633e-01, -1.1079e-01, 0.0),
    3: (-1.0, -3.8565e-02, -1.6302e-01, 1.1726e+00, -2.4398e+00, 2.0984e+00, -7.6606e-01, 0.0),
    4: (-29.871, -1.0704e-01, 1.2686e-01, 7.3452e-01, -2.0235e+00, 1.743e+00, -4.7771e-01, 0.0),
    5: (-5.7016, 1.8888e-02, 2.2849e-01, 2.4296e-03, -3.1513e-02, -4.4074e-01, 7.1968e-01, 0.0),
    6: (-29.475, -1.7826e-01, -1.7585e-01, -1.899e-01, 3.2006e+00, -8.8834e+00, 1.0135e+01, -4.1666e+00),
    7: (-1.0, -1.5665e-01, -3.1134e-02, -8.1771e-01, 2.9803e+00, -4.5556e+00, 3.3077e+00, -9.0858e-01),
    8: (-1.0, 3.1818e-01, -6.855e-01, 7.7158e-01, -5.9404e-01, 2.6623e-01, -6.0931e-02, 5.5365e-03),
    9: (-1.0, 1.555e-01, -1.8486e-01, 1.1344e-01, -5.9042e-02, 2.1119e-02, -4.1353e-03, 3.3115e-04),
    10: (-1.1533, -4.001e-01, 2.5334e-01, -1.0087e-01, 2.6127e-02, -4.1752e-03, 3.7449e-04, -1.4544e-05),
    11: (-4.4655, -1.6513e-01, 1.0858e-01, -5.4899e-02, 1.7648e-02, -3.3489e-03, 3.4147e-04, -1.4322e-05),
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
