"""US10036873B2/embodiment-1: wide-angle lens, 6 elements, 2.63 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.63 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.152, 0.307, (1.544, 55.9)),  # 1
    (-3.058, 0.03, None),
    (0.894, 0.303, (1.515, 56.5)),
    (0.88, 0.211, None),
    (0.0, 0.106, None),  # 5: stop
    (4.974, 0.461, (1.544, 55.9)),
    (-1.777, 0.037, None),
    (18.139, 0.27, (1.66, 20.4)),
    (3.217, 0.364, None),
    (-1.364, 0.571, (1.544, 55.9)),  # 10
    (-0.868, 0.04, None),
    (2.595, 0.648, (1.583, 30.2)),
    (1.117, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.342, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-89.662, 1.4246e-01, -8.8256e-02, 4.2965e-02, -9.0866e-03, 0.0, 0.0, 0.0),
    2: (-89.823, 1.2046e-01, -8.2974e-02, 5.1685e-02, -1.5541e-02, 0.0, 0.0, 0.0),
    3: (-0.88233, -1.0903e-01, -1.5998e-01, 1.9006e-01, -3.5459e-01, 0.0, 0.0, 0.0),
    4: (-4.0713, 3.0249e-01, -2.0578e-01, -2.1017e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 3.7337e-02, -1.0296e-01, 5.136e-01, -9.1491e-01, 0.0, 0.0, 0.0),
    7: (-1.8035, -2.2054e-01, 4.6318e-01, -1.0507e+00, 1.5375e+00, -1.6445e+00, 0.0, 0.0),
    8: (48.422, -3.5601e-01, 7.3229e-01, -2.2445e+00, 4.8187e+00, -6.1384e+00, 3.0734e+00, 0.0),
    9: (-19.643, -1.0952e-01, 1.7947e-01, -4.2365e-01, 7.008e-01, -6.2366e-01, 2.2175e-01, 0.0),
    10: (-0.79984, 1.3474e-01, -3.8368e-01, 1.2711e+00, -1.6754e+00, 1.3413e+00, -7.0416e-01, 1.7225e-01),
    11: (-8.1567, -1.0765e+00, 2.6278e+00, -4.4677e+00, 5.0863e+00, -3.3101e+00, 1.1084e+00, -1.4896e-01),
    12: (0.68064, -4.0322e-01, 3.725e-01, -2.5834e-01, 1.1901e-01, -3.3701e-02, 5.2723e-03, -3.5158e-04),
    13: (-5.5667, -1.705e-01, 1.0584e-01, -4.7105e-02, 1.2762e-02, -1.9787e-03, 1.5546e-04, -4.5385e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
