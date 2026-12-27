"""US9335522B2/embodiment-3: miniature camera lens, 6 elements, 3.87 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.87 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.393, 0.503, (1.535, 55.7)),  # 1
    (16.334, 0.05, None),
    (0.0, 0.276, None),  # 3: stop
    (-54.911, 0.24, (1.634, 23.8)),
    (7.224, 0.273, None),  # 5
    (-25.85, 0.803, (1.535, 55.7)),
    (-2.046, 0.595, None),
    (-0.743, 0.343, (1.65, 21.4)),
    (-1.355, 0.141, None),
    (2.504, 0.629, (1.53, 55.8)),  # 10
    (53.624, 0.122, None),
    (1.042, 0.476, (1.53, 55.8)),
    (0.925, 0.9, None),
    (0.0, 0.35, (1.517, 64.2)),
    (0.0, 0.275, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.79736, -9.6578e-03, -7.9311e-03, 5.9158e-04, -7.1778e-03, -4.4324e-03, 0.0, 0.0),
    2: (88.254, -3.063e-02, 7.4552e-03, -5.0894e-02, 2.1919e-02, 3.0319e-06, 0.0, 0.0),
    4: (90.0, -8.4087e-02, 3.2941e-02, -1.0065e-02, -1.2582e-02, 1.7462e-09, 0.0, 0.0),
    5: (-39.522, -6.5298e-02, 3.7858e-02, -2.4432e-02, 2.3526e-02, -1.158e-02, 0.0, 0.0),
    6: (88.434, -5.0923e-02, -4.7298e-02, 6.3969e-02, -1.093e-01, 8.0226e-02, -1.9485e-02, 0.0),
    7: (0.93889, 3.4805e-03, -3.6848e-02, 3.7494e-02, -2.4363e-02, 2.0501e-04, 3.8476e-03, -1.95e-05),
    8: (-1.1311, 1.9229e-01, -2.9442e-01, 2.9458e-01, -2.0314e-01, 7.8692e-02, -1.1908e-02, -4.6125e-07),
    9: (-1.0052, -1.2061e-02, 1.124e-02, -1.284e-02, 7.793e-03, -2.0656e-03, 2.4669e-04, 0.0),
    10: (-9.3512, 4.5086e-02, -1.3185e-02, 4.3176e-04, 1.4548e-04, -1.6337e-05, 3.9289e-07, 0.0),
    11: (90.0, 1.0435e-01, -3.5474e-02, 4.7123e-03, -1.5125e-04, -2.1565e-05, 1.4188e-06, 0.0),
    12: (-3.4763, -6.8856e-03, -1.4837e-02, 2.8711e-03, 1.8286e-04, -9.1415e-05, 8.2404e-06, -2.3899e-07),
    13: (-3.0784, -5.6415e-03, -1.3557e-02, 4.4989e-03, -6.9336e-04, 5.8328e-05, -2.595e-06, 4.7262e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
