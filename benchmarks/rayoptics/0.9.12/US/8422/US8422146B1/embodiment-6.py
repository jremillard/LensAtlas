"""US8422146B1/embodiment-6: miniature camera lens, 4 elements, 2.75 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.75 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.41703, 0.389, (1.544, 55.9)),  # 1
    (11.9727, 0.04, None),
    (0.0, 0.264, None),  # 3: stop
    (28.5714, 0.23, (1.634, 23.8)),
    (3.4004, 0.218, None),  # 5
    (-2.77224, 0.911, (1.544, 55.9)),
    (-0.61415, 0.058, None),
    (-18.1818, 0.5, (1.544, 55.9)),
    (0.7928, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-12.2323, 5.10029e-01, -1.06088e+00, 1.84196e+00, -2.7589e+00, 1.80386e+00, -1.52815e+00),
    2: (-9.98978, -7.22133e-02, -2.3486e-01, -3.41822e-01, 3.07991e+00, -2.01508e+01, 3.80088e+01),
    4: (-1.0, -2.95914e-01, 3.40865e-01, -8.28632e+00, 3.95223e+01, -9.874e+01, 9.98312e+01),
    5: (-30.0, 9.10533e-02, -6.0703e-01, 2.09979e+00, -7.26054e+00, 1.36069e+01, -9.86533e+00),
    6: (9.65883, 8.50358e-02, 6.29569e-01, -1.64858e+00, 4.9724e+00, -7.68069e+00, 4.57393e+00),
    7: (-3.69223, -4.89251e-01, 1.00204e+00, -1.46165e+00, 1.32361e+00, -2.9369e-01, -1.06183e-01),
    8: (-30.0, -8.03293e-02, 5.77086e-03, 4.89152e-02, -2.58314e-02, 4.83545e-03, -3.32426e-04),
    9: (-7.50404, -1.42644e-01, 8.32178e-02, -3.99356e-02, 1.05548e-02, -1.27251e-03, 2.77095e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
