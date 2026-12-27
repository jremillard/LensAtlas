"""US9904034B2/embodiment-2: wide-angle lens, 4 elements, 1.91 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.91 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.147, 0.288, (1.544, 56)),  # 1
    (2.65, 0.1, None),
    (0.0, 0.111, None),  # 3: stop
    (-1.986, 0.2, (1.66, 20.4)),
    (-2.242, 0.261, None),  # 5
    (-3.226, 0.526, (1.544, 56)),
    (-0.722, 0.1, None),
    (1.532, 0.243, (1.607, 26.6)),
    (0.759, 0.369, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.073181, 8.4949e-02, 5.46e-01, -5.4919e-01, 1.5337e+00, 3.7983e+00, 0.0, 0.0),
    2: (-16.175, 3.1858e-01, -2.5493e-01, 5.1973e+00, -1.9824e+01, 2.0017e+01, 1.0175e+01, 0.0),
    4: (0.73545, -1.796e-01, -3.7075e-01, -1.8684e+00, 1.629e-01, -1.5044e+01, 0.0, 0.0),
    5: (3.7527, 2.7845e-04, 3.0845e-02, -1.0466e+00, 4.5747e-01, -6.8798e+00, 0.0, 0.0),
    6: (4.8684, 3.2333e-02, -6.6362e-02, 3.3135e-01, -9.2498e-02, -2.9933e-01, 1.5854e-01, -3.2318e-01),
    7: (-1.3457, 1.6983e-01, -4.4846e-01, 3.044e-01, -2.1863e-02, 4.6412e-01, 2.5195e-02, 0.0),
    8: (-26.658, -3.5143e-02, -1.6945e-01, 2.0821e-01, -1.4489e-01, 6.0505e-02, -1.1819e-02, 6.2592e-04),
    9: (-6.3949, -9.1797e-02, 3.6336e-02, -3.3242e-02, 2.4893e-02, -1.1868e-02, 2.8423e-03, -2.5541e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
