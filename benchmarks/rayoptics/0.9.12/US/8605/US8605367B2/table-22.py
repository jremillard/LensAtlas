"""US8605367B2/table-22: miniature camera lens, 5 elements, 1.78 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.78 / 2.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.055, None),  # 1: stop
    (0.81969, 0.322, (1.544, 55.9)),
    (-4.3018, 0.051, None),
    (-19.7412, 0.2, (1.64, 23.3)),
    (1.60742, 0.135, None),  # 5
    (-41.6667, 0.18, (1.544, 55.9)),
    (9.7943, 0.084, None),
    (-2.60295, 0.328, (1.544, 55.9)),
    (-0.45668, 0.052, None),
    (-9.3458, 0.302, (1.544, 55.9)),  # 10
    (0.50933, 0.3, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.856088, 8.36381e-02, -1.1649e+00, 3.81952e+00, -8.76283e+01, -2.53399e+00, 0.0, 0.0),
    3: (-2.98357, -8.14247e-01, -6.72879e+00, 2.33087e+01, -9.84435e+01, 1.56329e+02, 0.0, 0.0),
    4: (-90.0, -9.45574e-01, -4.45859e+00, 6.26199e+00, 7.21687e+01, 4.80669e+00, 0.0, 0.0),
    5: (1.0, -1.67166e-01, -1.82992e+00, 1.24372e+01, -2.15819e+01, 4.78919e+01, 0.0, 0.0),
    6: (-1.0, -8.85519e-01, -7.67036e-01, 6.3163e+00, -4.68362e+00, -1.56873e+01, 0.0, 0.0),
    7: (-2.46493, -6.29073e-01, -5.39209e-01, -1.53076e-01, 5.75679e+00, 2.0713e+01, 0.0, 0.0),
    8: (18.0048, 2.51642e-01, -7.00428e-01, 4.19249e+01, -3.89287e+02, 1.70638e+03, -3.77773e+03, 3.34556e+03),
    9: (-2.95795, -4.4631e-01, 1.36385e+00, 1.84093e+01, -4.66376e+01, -3.1336e+01, 1.78128e+02, -1.36712e+02),
    10: (-90.0, -1.77114e+00, 7.61051e+00, -1.8083e+01, 2.80449e+01, -2.74345e+01, 1.5419e+01, -4.10329e+00),
    11: (-6.15244, -1.19397e+00, 3.68314e+00, -8.42979e+00, 1.27384e+01, -1.21457e+01, 6.4851e+00, -1.46883e+00),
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
