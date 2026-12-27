"""US8804253B2/embodiment-3: miniature camera lens, 5 elements, 4.17 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.17 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.163, None),  # 1: stop
    (1.67847, 0.543, (1.544, 55.9)),
    (91.2199, 0.053, None),
    (-6.2189, 0.275, (1.634, 23.8)),
    (7.1967, 0.116, None),  # 5
    (1.83142, 0.3, (1.544, 55.9)),
    (2.08823, 0.745, None),
    (18.747, 0.525, (1.544, 55.9)),
    (-5.0366, 0.386, None),
    (5.0773, 0.758, (1.544, 55.9)),  # 10
    (1.61295, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.705254, -1.25467e-02, -1.82267e-02, -5.0525e-02, 3.41161e-02, -4.87213e-02, 0.0),
    3: (-1.0, -5.65578e-02, -6.48656e-02, -4.0819e-02, 1.2856e-01, -9.36928e-02, 0.0),
    4: (-15.0, 1.84461e-01, -1.99966e-01, 1.85573e-01, -7.92357e-02, 1.23022e-02, 0.0),
    5: (-1.0, 1.52644e-01, 2.20685e-02, -1.57059e-02, -1.64554e-02, 6.4985e-03, 0.0),
    6: (-0.0395369, -2.23941e-01, 1.99159e-01, -1.9104e-01, 1.63121e-01, -4.40342e-02, 0.0),
    7: (-2.33181, -1.15345e-01, 3.18188e-02, 3.54952e-02, -4.41982e-02, 3.08851e-02, 5.62641e-03),
    8: (-1.0, 2.02838e-03, -4.03546e-03, -7.92789e-02, 1.0882e-01, -6.40046e-02, 1.31469e-02),
    9: (2.09657, -4.79242e-02, 4.82762e-05, 3.80681e-03, 7.04317e-03, -2.98579e-03, 1.50779e-04),
    10: (-1.0, -2.55879e-01, 1.73881e-02, 2.6769e-02, -4.57554e-03, 1.28609e-04, -1.40231e-04),
    11: (-3.27323, -1.5479e-01, 6.77337e-02, -2.34675e-02, 5.19227e-03, -6.41551e-04, 3.25239e-05),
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
