"""US10036873B2/embodiment-7: wide-angle lens, 6 elements, 2.89 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.89 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.011, 0.535, (1.544, 55.9)),  # 1
    (-2.536, 0.05, None),
    (1.422, 0.25, (1.639, 23.5)),
    (0.939, 0.181, None),
    (0.0, 0.096, None),  # 5: stop
    (8.983, 0.526, (1.544, 55.9)),
    (-1.35, 0.03, None),
    (8.466, 0.27, (1.639, 23.5)),
    (2.528, 0.166, None),
    (0.0, 0.396, None),  # 10
    (-1.877, 0.698, (1.544, 55.9)),
    (-0.654, 0.04, None),
    (-98.696, 0.404, (1.535, 55.8)),
    (0.764, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.15, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-63.058, 2.4474e-02, -1.9979e-02, 1.3937e-02, -4.724e-03, 6.319e-04, 0.0, 0.0),
    2: (-51.332, 9.2434e-03, 5.981e-04, 3.0246e-03, -3.1582e-03, 8.1847e-04, 0.0, 0.0),
    3: (-3.8817, 8.9277e-02, -3.5708e-01, 4.2072e-01, -3.8915e-01, 6.1788e-02, 0.0, 0.0),
    4: (-3.9585, 5.3496e-02, 1.6759e-01, -8.7486e-01, 1.2297e+00, 0.0, 0.0, 0.0),
    6: (40.546, -5.0979e-02, -7.4311e-02, 2.3292e-01, -4.414e-01, 2.8832e-02, 6.4804e-01, 0.0),
    7: (-1.3244, -8.7629e-02, 9.7734e-02, -4.9372e-01, 4.5088e-01, -2.4922e-02, -3.2202e-01, 0.0),
    8: (-9.9323, -1.7236e-01, 4.8997e-01, -1.1298e+00, 1.4829e+00, -9.7207e-01, 2.2093e-01, 0.0),
    9: (-50.0, 1.5119e-01, -5.2994e-01, 1.349e+00, -2.2878e+00, 2.3521e+00, -1.301e+00, 2.9556e-01),
    11: (-1.8679, -2.7206e-01, 9.1578e-01, -2.783e+00, 4.9859e+00, -4.9777e+00, 2.6257e+00, -5.6711e-01),
    12: (-4.1819, -5.2959e-01, 1.049e+00, -1.5237e+00, 1.321e+00, -5.9978e-01, 1.3153e-01, -1.0753e-02),
    13: (63.498, -1.7707e-01, 1.0879e-01, -4.6882e-02, 1.7023e-02, -4.1071e-03, 5.3789e-04, -2.8872e-05),
    14: (-5.9454, -1.4606e-01, 9.636e-02, -4.6474e-02, 1.4098e-02, -2.7063e-03, 2.9816e-04, -1.4019e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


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
