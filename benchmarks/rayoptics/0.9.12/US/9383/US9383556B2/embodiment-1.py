"""US9383556B2/embodiment-1: miniature camera lens, 4 elements, 5.67 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.67 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.844, 0.76, (1.544, 55.9)),  # 1
    (11.022, 0.072, None),
    (0.0, 0.662, None),  # 3: stop
    (-1.519, 0.672, (1.65, 21.5)),
    (-2.416, 0.05, None),  # 5
    (-27.204, 0.743, (1.583, 30.2)),
    (-3.7, 1.027, None),
    (-3.305, 1.041, (1.65, 21.5)),
    (-10.055, 0.6, None),
    (0.0, 0.5, (1.517, 64.2)),  # 10
    (0.0, 0.634, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.6598, 2.2711e-02, -1.0369e-02, 3.1523e-02, -3.5682e-02, 2.4398e-02, -7.5535e-03, 0.0),
    2: (-90.0, 1.4612e-02, -1.8379e-02, 2.9984e-02, -3.1326e-02, 7.4403e-03, 0.0, -6.0211e-12),
    4: (0.05289, 8.1879e-02, 5.78e-02, -1.6272e-01, 1.5905e-01, -6.4696e-02, 2.8283e-12, 1.1074e-13),
    5: (-39.257, -1.027e-01, 2.9585e-01, -3.3692e-01, 2.2179e-01, -7.1204e-02, 1.0074e-02, -2.5441e-06),
    6: (51.362, 1.1822e-01, -2.8148e-01, 4.1702e-01, -3.7219e-01, 1.8845e-01, -5.059e-02, 5.6623e-03),
    7: (-37.573, -1.1371e-01, 1.0388e-01, -1.311e-01, 1.2147e-01, -6.4204e-02, 1.7126e-02, -1.7751e-03),
    8: (-2.4763, 1.7548e-03, -5.8216e-02, 3.6556e-02, -1.1884e-02, 2.3426e-03, -2.4472e-04, 1.0095e-05),
    9: (10.06, 3.2788e-02, -5.2572e-02, 2.8829e-02, -9.1928e-03, 1.7151e-03, -1.7126e-04, 7.0704e-06),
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
