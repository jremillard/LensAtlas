"""US10156702B2/embodiment-1: miniature camera lens, 6 elements, 4.36 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.36 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.408, None),  # 1: stop
    (1.697, 0.509, (1.545, 56)),
    (4.524, 0.135, None),
    (7.141, 0.23, (1.66, 20.4)),
    (2.756, 0.163, None),  # 5
    (2.653, 0.487, (1.544, 55.9)),
    (8.96, 0.474, None),
    (8.319, 0.32, (1.584, 28.2)),
    (7.472, 0.457, None),
    (4.19, 0.513, (1.544, 55.9)),  # 10
    (45.102, 0.392, None),
    (3.797, 0.35, (1.544, 55.9)),
    (1.324, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.402, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.64207, 1.8711e-02, -2.6526e-04, 1.3869e-02, -2.3039e-02, 1.5196e-02, -4.5223e-03, 0.0),
    3: (-19.973, 1.608e-02, 3.418e-02, -1.2118e-01, 9.8734e-02, -2.3116e-02, -1.2134e-03, 0.0),
    4: (2.6589, -7.6149e-02, 1.547e-01, -2.989e-01, 3.0873e-01, -1.3671e-01, 2.1513e-02, 0.0),
    5: (-3.3602, -9.2281e-02, 2.03e-01, -3.5097e-01, 4.0023e-01, -2.1445e-01, 4.4965e-02, 0.0),
    6: (2.4834, -1.0105e-01, 5.4832e-02, -2.1799e-02, -2.3799e-01, 4.5348e-01, -3.4277e-01, 9.452e-02),
    7: (-90.0, -2.4082e-02, -5.6818e-02, 1.7905e-01, -4.126e-01, 4.4495e-01, -2.4547e-01, 5.4268e-02),
    8: (20.258, -1.4655e-01, -1.8207e-02, 1.1969e-01, -2.312e-01, 1.7251e-01, -6.2248e-02, 8.3737e-03),
    9: (-3.6892, -1.4593e-01, -2.5615e-02, 1.2124e-01, -1.4413e-01, 7.613e-02, -1.364e-02, 0.0),
    10: (-66.937, 1.1522e-01, -2.3573e-01, 1.7639e-01, -9.3446e-02, 2.6517e-02, -2.9752e-03, 4.7927e-05),
    11: (-12.627, 1.0755e-01, -1.3433e-01, 7.2447e-02, -2.7237e-02, 6.6367e-03, -8.7028e-04, 4.5415e-05),
    12: (-90.0, -2.3e-01, 9.6625e-02, -2.3105e-02, 4.6369e-03, -7.4045e-04, 7.0327e-05, -2.7701e-06),
    13: (-8.2176, -1.4802e-01, 7.4244e-02, -3.0435e-02, 8.3774e-03, -1.3674e-03, 1.1794e-04, -4.1045e-06),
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
