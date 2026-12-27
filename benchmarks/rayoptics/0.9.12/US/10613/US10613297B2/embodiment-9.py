"""US10613297B2/embodiment-9: miniature camera lens, 6 elements, 4.33 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.33 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.285, None),  # 1: stop
    (2.196, 0.613, (1.545, 56.1)),
    (-32.153, 0.15, None),
    (-25.27, 0.24, (1.65, 21.4)),
    (5.92, 0.384, None),  # 5
    (29.025, 0.55, (1.614, 26)),
    (32.847, 0.208, None),
    (-10.511, 0.85, (1.545, 56.1)),
    (-1.831, 0.356, None),
    (42.846, 0.547, (1.614, 26)),  # 10
    (4.603, 0.844, None),
    (13.741, 0.403, (1.534, 55.9)),
    (2.03, 0.3, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.13, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.060265, -1.8998e-03, 7.8787e-03, -1.7396e-02, 1.4929e-02, -4.8744e-03, -1.5296e-03, 0.0),
    3: (-90.0, -1.3478e-02, -1.7023e-03, 9.045e-02, -1.8557e-01, 1.4084e-01, -4.0236e-02, 9.2204e-08),
    4: (-90.0, -5.0837e-02, 9.8624e-02, -2.7408e-02, -1.0768e-01, 1.1649e-01, -3.6571e-02, 0.0),
    5: (-89.806, -1.3082e-02, 4.5493e-02, -1.1779e-02, -7.3151e-02, 7.3135e-02, -2.3473e-02, 0.0),
    6: (84.369, -1.2799e-01, 1.2132e-01, -3.1826e-01, 4.5396e-01, -3.9166e-01, 1.7518e-01, -3.2052e-02),
    7: (-90.0, -1.2221e-01, 1.5318e-01, -2.2242e-01, 1.8258e-01, -8.7173e-02, 2.4575e-02, -3.0894e-03),
    8: (2.6067, -7.8321e-02, 1.4633e-01, -1.5934e-01, 8.5047e-02, -2.067e-02, 1.9179e-03, 0.0),
    9: (-0.82233, -5.8543e-03, 3.4823e-02, -2.469e-02, -2.0956e-03, 8.343e-03, -3.5527e-03, 5.3984e-04),
    10: (-22.546, -2.3444e-02, 2.2181e-02, -3.5138e-02, 1.7923e-02, -4.6441e-03, 4.865e-04, 0.0),
    11: (2.0564, -1.9068e-02, -6.4295e-03, -6.4893e-04, 1.4871e-03, -4.8409e-04, 6.6952e-05, -3.514e-06),
    12: (-5.3252, -1.1913e-01, 3.4715e-02, -9.1856e-03, 3.2726e-03, -8.1191e-04, 1.0113e-04, -4.9154e-06),
    13: (-0.56926, -1.3989e-01, 5.0531e-02, -1.5665e-02, 3.2686e-03, -4.2835e-04, 3.1103e-05, -9.5524e-07),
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
