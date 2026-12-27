"""US8390940B2/embodiment-10: miniature camera lens, 6 elements, 2.63 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.63 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.03875, 0.327, (1.544, 55.9)),
    (11.0701, 0.063, None),
    (57.558, 0.18, (1.65, 21.4)),
    (2.47592, 0.112, None),  # 5
    (5.0727, 0.2, (1.634, 23.8)),
    (3.7397, 0.1, None),
    (1.83142, 0.268, (1.544, 55.9)),
    (2.03779, 0.285, None),
    (-4.0023, 0.315, (1.544, 55.9)),  # 10
    (-0.79871, 0.25, None),
    (-7.7526, 0.236, (1.544, 55.9)),
    (0.97432, 0.35, None),
    (0.0, 0.242, (1.517, 64.2)),
    (0.0, 0.213, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.410712, 5.61822e-02, 4.48907e-02, 4.83707e-02, -3.41755e-01, 4.12332e-01, 0.0, 0.0),
    3: (-2.66474, 2.38525e-03, -2.59822e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-30.0, -7.80687e-02, 1.78863e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-9.78989, -1.06381e-01, -3.20961e-01, 6.95138e-01, -2.23654e+00, 1.50838e+00, 0.0, 0.0),
    6: (-4.39173, -1.88514e-01, -9.8921e-01, 2.6382e-01, 1.12165e+00, 2.34183e-01, 0.0, 0.0),
    7: (25.9678, -2.17319e-01, -1.46966e-01, 2.07711e-01, 6.33421e-02, 1.74922e+00, 0.0, 0.0),
    8: (-22.5292, -1.80484e-01, -2.50305e-02, 2.52885e-01, 1.24402e-02, -8.42082e-01, 0.0, 0.0),
    9: (-20.4474, -1.54219e-01, -9.4003e-02, 4.53352e-02, 4.36736e-02, -8.44201e-02, 0.0, 0.0),
    10: (14.5567, -9.36454e-02, -3.87628e-02, 1.43575e+00, -5.44816e+00, 8.99926e+00, -7.63581e+00, 2.71156e+00),
    11: (-3.14937, -1.46943e-01, 1.03132e-01, 6.39287e-01, -6.35834e-01, -1.58872e-01, 3.67197e-01, -1.07436e-01),
    12: (-18.849, -5.02953e-01, 7.27947e-01, -6.38489e-01, 3.83051e-01, -1.46397e-01, 3.14689e-02, -2.8705e-03),
    13: (-8.01485, -3.24521e-01, 3.53701e-01, -3.11152e-01, 1.77138e-01, -6.43594e-02, 1.313e-02, -1.1035e-03),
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
