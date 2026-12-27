"""US8810921B1/embodiment-2: miniature camera lens, 5 elements, 2.82 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.82 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.581, 0.326, (1.565, 56.5)),
    (1.73, 0.119, None),
    (1.546, 0.365, (1.565, 56.5)),
    (6.734, 0.385, None),  # 5
    (-2.286, 0.34, (1.639, 23.5)),
    (-100.0, 0.089, None),
    (-3.248, 0.686, (1.535, 55.7)),
    (-0.757, 0.03, None),
    (1.519, 0.45, (1.535, 55.7)),  # 10
    (0.654, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.44, 2.0712e-01, 3.6022e-02, -3.1912e+00, 1.6162e+01, -4.2613e+01, 5.7294e+01, -3.1203e+01),
    3: (-4.3741, -2.0854e-01, -5.4411e-01, 3.0374e+00, -1.0392e+01, 1.7075e+01, -1.1527e+01, 1.5444e+00),
    4: (-2.6811, -1.9881e-01, -4.5914e-01, 2.0855e+00, -9.1799e+00, 1.8178e+01, -1.3704e+01, 2.8006e+00),
    5: (-30.0, -1.2865e-01, -4.0262e-01, 8.1983e-01, -4.151e+00, 1.1192e+01, -1.1994e+01, 4.6723e+00),
    6: (-7.2881, -4.0182e-01, -7.0904e-01, 2.5204e+00, -8.5171e+00, 2.3133e+01, -2.8987e+01, 1.2992e+01),
    7: (5.0, -1.3876e-01, 6.3492e-01, -4.0397e+00, 9.0307e+00, -9.2313e+00, 4.4713e+00, -8.3938e-01),
    8: (0.36406, 1.4555e-01, 1.1014e+00, -6.3129e+00, 1.3234e+01, -1.3681e+01, 7.0977e+00, -1.4928e+00),
    9: (-3.3924, -3.0319e-01, 4.7908e-01, -4.8775e-01, 1.4841e-01, 3.6668e-01, -3.4095e-01, 8.1853e-02),
    10: (-0.35027, -4.4184e-01, 3.1468e-01, -1.6451e-01, 6.4034e-02, -1.9942e-02, 4.1909e-03, -4.1165e-04),
    11: (-4.0049, -2.1293e-01, 1.7486e-01, -1.0856e-01, 4.5946e-02, -1.244e-02, 1.8901e-03, -1.2052e-04),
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
