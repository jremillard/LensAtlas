"""US8325429B2/embodiment-3: miniature camera lens, 5 elements, 3.71 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.71 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.72233, 0.522, (1.544, 55.9)),  # 1
    (17.439, 0.035, None),
    (0.0, 0.005, None),  # 3: stop
    (3.5724, 0.28, (1.634, 23.8)),
    (2.06413, 0.466, None),  # 5
    (-22.1589, 0.28, (1.634, 23.8)),
    (39.5502, 0.107, None),
    (-2.67316, 1.004, (1.544, 55.9)),
    (-0.79236, 0.043, None),
    (3.9648, 0.474, (1.53, 55.8)),  # 10
    (0.83298, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.673, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.34714, 2.14267e-01, -2.38722e-01, 2.36266e-01, -2.30972e-01, 1.36699e-01, -6.3742e-02, 0.0),
    2: (-73.9758, -5.78453e-02, 9.51983e-02, -2.62008e-01, 2.35166e-01, -1.30171e-01, 2.59403e-02, 0.0),
    4: (-4.0035, -3.22421e-02, 8.55417e-02, 1.59755e-01, -9.29726e-01, 1.47907e+00, -7.91055e-01, 0.0),
    5: (-10.6945, 1.46641e-01, -1.4386e-01, 3.60806e-01, -4.28931e-01, 2.05872e-01, 3.75938e-02, 0.0),
    6: (83.4774, -1.45404e-01, -3.37313e-01, 4.70946e-01, -5.84901e-01, 3.49272e-01, 0.0, 0.0),
    7: (8.79978, -1.82212e-02, -1.20186e-01, 4.32936e-02, 2.73759e-02, -1.26625e-02, 0.0, 0.0),
    8: (2.75311, 1.30496e-01, 6.45182e-02, -2.34599e-01, 2.76377e-01, -1.43321e-01, 3.07757e-02, -1.05124e-03),
    9: (-3.82107, -2.05038e-01, 1.56779e-01, -1.23131e-01, 5.57971e-02, -2.74131e-03, -1.30597e-03, -3.78004e-04),
    10: (1.93095, -1.55578e-01, 3.74929e-02, 3.76657e-04, -2.25675e-03, 5.76331e-04, -5.25924e-05, 0.0),
    11: (-5.90033, -8.53522e-02, 3.26377e-02, -1.03212e-02, 2.26481e-03, -2.96395e-04, 1.77256e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
