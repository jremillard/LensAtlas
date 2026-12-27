"""US11860447B2/embodiment-4: camera lens, 5 elements, 10.5 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.5 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.256, None),  # 1: stop
    (2.903, 2.09, (1.545, 56.1)),
    (-13.22, 0.04, None),
    (11.569, 0.4, (1.669, 19.5)),
    (3.935, 2.777, None),  # 5
    (-9.162, 0.3, (1.544, 56)),
    (6.219, 0.002, None),
    (0.0, 0.52, None),
    (-14.286, 0.309, (1.686, 18.4)),
    (127.861, 0.606, None),  # 10
    (-6.934, 0.996, (1.705, 17)),
    (-5.747, 0.331, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40186, 1.3844e-04, 5.3994e-04, -2.2139e-04, 3.5761e-05, -5.4971e-07, -4.3147e-07, 1.4033e-08, 0.0, 0.0),
    3: (23.791, -9.8872e-03, 8.6828e-03, -2.4001e-03, 3.359e-04, -2.4298e-05, 7.8204e-07, 0.0, 0.0, 0.0),
    4: (-58.306, -2.3916e-02, 8.6894e-03, 3.1341e-04, -7.8355e-04, 1.676e-04, -1.1107e-05, 0.0, 0.0, 0.0),
    5: (-19.517, 2.1705e-02, -2.1483e-02, 1.7029e-02, -7.2813e-03, 1.7485e-03, -2.1644e-04, 1.0786e-05, 0.0, 0.0),
    6: (26.866, -2.1245e-02, -8.5721e-02, 1.233e-01, -1.1412e-01, 6.6576e-02, -2.2109e-02, 3.1494e-03, 0.0, 0.0),
    7: (-42.024, 3.3502e-03, -1.0303e-02, -4.9246e-02, 6.1019e-02, -2.9983e-02, 5.3082e-03, 0.0, 0.0, 0.0),
    9: (38.776, -1.7283e-01, 4.3857e-01, -6.9245e-01, 5.2827e-01, -2.0607e-01, 3.0033e-02, 3.5892e-03, -1.1262e-03, 0.0),
    10: (-59.0, -1.8102e-01, 4.1262e-01, -5.6637e-01, 4.2527e-01, -1.8978e-01, 5.0785e-02, -7.4947e-03, 4.6557e-04, 0.0),
    11: (-11.533, -8.5203e-02, 7.39e-02, -1.1976e-02, -2.8655e-02, 2.4575e-02, -9.2721e-03, 1.8819e-03, -1.997e-04, 8.7077e-06),
    12: (-0.083562, -1.3648e-01, 1.3691e-01, -1.2778e-01, 8.9307e-02, -4.1219e-02, 1.1949e-02, -2.0847e-03, 1.9953e-04, -8.0358e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
