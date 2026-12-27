"""US8599498B2/table-19: miniature camera lens, 5 elements, 5.34 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.34 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.156092, 1.043, (1.544, 55.9)),  # 1
    (-18.855175, 0.084, None),
    (4.004407, 0.369, (1.614, 25.6)),
    (1.388526, 0.229, None),
    (0.0, 0.197, None),  # 5: stop
    (-25.0, 1.3, (1.544, 55.9)),
    (-1.752895, 0.9, None),
    (-8.225193, 0.3, (1.65, 21.4)),
    (-9.18919, 0.394, None),
    (-1.798193, 0.743, (1.53, 55.8)),  # 10
    (-24.390244, 0.405, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.519139, 1.38497e-04, -1.32326e-03, 1.83723e-05, -8.30042e-05, -1.24466e-04, 0.0, 0.0),
    2: (-20.0, 8.36856e-03, 3.20471e-03, -3.62902e-03, 1.60997e-03, -1.89712e-04, 0.0, 0.0),
    3: (-1.15623, -9.70115e-02, 5.68621e-02, -8.11693e-03, -1.5382e-03, 5.87386e-04, 0.0, 0.0),
    4: (0.592508, -1.2974e-01, 5.5383e-02, 1.10545e-01, -1.95428e-01, 2.20379e-01, 0.0, 0.0),
    6: (10.6934, -2.90364e-02, -4.84192e-02, 1.31327e-01, -2.58616e-01, 2.13078e-01, 0.0, 0.0),
    7: (-2.03061, -8.22436e-02, -1.16345e-02, -1.33374e-03, -3.78817e-03, -9.94329e-04, 0.0, 0.0),
    8: (2.33948, -6.91883e-02, -5.87707e-02, 4.77885e-02, -1.71711e-02, -1.01105e-02, 5.99492e-03, 0.0),
    9: (2.28085, -4.32134e-02, -6.48762e-02, 7.26585e-02, -4.20878e-02, 1.189e-02, -1.22356e-03, 0.0),
    10: (0.303263, -2.50188e-02, 4.08868e-03, 1.52666e-02, -1.40881e-03, -9.00954e-04, -1.93865e-04, 1.63689e-04),
    11: (120.419, -5.07589e-02, 1.17212e-02, -2.10172e-03, 7.49859e-05, 2.19369e-05, 2.22728e-06, -1.01072e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
