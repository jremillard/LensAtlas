"""US9201216B2/embodiment-8: miniature camera lens, 6 elements, 3.44 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.44 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.087, None),  # 1: stop
    (2.197, 0.24, (1.535, 56.3)),
    (2.064, 0.101, None),
    (1.34, 0.338, (1.535, 56.3)),
    (1.713, 0.156, None),  # 5
    (4.521, 0.623, (1.544, 55.9)),
    (-1.942, 0.264, None),
    (-0.996, 0.579, (1.65, 21.4)),
    (-2.015, 0.176, None),
    (-15.574, 0.24, (1.544, 55.9)),  # 10
    (-22.326, 0.05, None),
    (1.292, 0.778, (1.535, 56.3)),
    (1.274, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.554, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-18.575, 9.9371e-02, 1.5215e-02, -4.8966e-01, 7.9182e-01, -6.1282e-01, 0.0, 0.0),
    3: (-5.1303, -4.4448e-01, 1.0979e+00, -2.324e+00, 2.3304e+00, -1.1007e+00, 0.0, 0.0),
    4: (-0.45364, -5.3097e-01, 8.4647e-01, -1.6581e+00, 1.6951e+00, -1.2147e+00, 3.4122e-01, 0.0),
    5: (0.56417, -2.8595e-01, 3.7353e-02, 1.8581e-01, -7.5398e-01, 6.6732e-01, -2.244e-01, 0.0),
    6: (3.0, -1.6789e-01, -8.8489e-02, 9.9012e-02, -6.0571e-02, -2.1203e-01, 1.7337e-01, 0.0),
    7: (-1.0473, -1.5652e-01, -5.9621e-02, 1.4702e-01, -1.2411e-01, -1.1167e-02, 4.0901e-02, 0.0),
    8: (-1.4128, -9.1222e-02, 6.9053e-02, 4.0401e-01, -8.289e-01, 6.1161e-01, -1.5475e-01, 0.0),
    9: (-2.2081, -1.6495e-01, 3.0748e-01, -2.4096e-01, 1.0791e-01, -3.5191e-02, 8.2714e-03, 0.0),
    10: (3.0002, 2.0776e-01, -2.4506e-01, 1.285e-01, -3.8174e-02, -5.1522e-03, 3.968e-03, 0.0),
    11: (-0.52607, 2.7687e-01, -3.6249e-01, 3.0165e-01, -1.7269e-01, 6.0617e-02, -1.1466e-02, 8.919e-04),
    12: (-3.6812, -1.1561e-01, 2.7445e-02, 1.5008e-02, -1.0621e-02, 2.35e-03, -1.7812e-04, -1.2558e-06),
    13: (-1.4198, -1.9955e-01, 1.0624e-01, -4.3883e-02, 1.287e-02, -2.4187e-03, 2.5402e-04, -1.1268e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
