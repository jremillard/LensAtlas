"""US8743479B2/embodiment-4: miniature camera lens, 5 elements, 3.18 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.18 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.41957, 0.513, (1.569, 71.3)),  # 1
    (3.381, 0.088, None),
    (0.0, 0.094, None),  # 3: stop
    (1.76412, 0.23, (1.64, 23.3)),
    (1.32518, 0.137, None),  # 5
    (14.9896, 0.494, (1.544, 55.9)),
    (-1.82814, 0.347, None),
    (-1.06545, 0.305, (1.64, 23.3)),
    (-0.98245, 0.043, None),
    (-45.4545, 0.749, (1.544, 55.9)),  # 10
    (1.37445, 0.45, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.0628349, 3.06196e-03, 5.83453e-02, -9.95031e-02, 2.68971e-01, -2.50266e-01, 1.28587e-01, 0.0),
    2: (-20.0, -7.51857e-02, 1.32631e-01, 3.74908e-01, -1.49287e+00, 2.22463e+00, -1.35362e+00, 0.0),
    4: (-3.93736, -4.59255e-01, 1.13264e-01, -3.32304e-01, 5.98379e-01, -1.2964e-01, -2.03336e+00, 0.0),
    5: (-0.979654, -3.49822e-01, -5.10889e-02, 4.93364e-01, -4.94095e-01, -1.19399e+00, 9.97571e-01, 0.0),
    6: (-3.35126, 8.65503e-02, -4.42813e-02, 4.24904e-01, 5.58771e-02, -1.75993e+00, 2.41496e+00, -1.02108e+00),
    7: (0.868361, 3.65375e-02, -6.85988e-02, 3.94719e-02, 4.38203e-01, -6.02879e-01, 7.98787e-01, 0.0),
    8: (-1.15297, 4.09897e-01, -8.14522e-01, 4.8615e-01, -2.10638e-01, 4.76362e-01, -7.75542e-01, 2.16157e-01),
    9: (-0.648291, 4.68642e-01, -5.38333e-01, 2.2476e-01, 1.74374e-01, -8.60945e-02, -1.11467e-01, 6.39583e-02),
    10: (-1.0, -2.92986e-01, 5.04462e-02, 6.65874e-04, 3.24633e-02, -1.29266e-02, -1.7191e-02, 1.16598e-02),
    11: (-11.3906, -1.31707e-01, 7.12963e-02, -4.04165e-02, 1.40593e-02, -2.99235e-03, 2.78757e-04, 0.0),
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
