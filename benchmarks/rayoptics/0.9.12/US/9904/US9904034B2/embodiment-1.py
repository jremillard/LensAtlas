"""US9904034B2/embodiment-1: miniature camera lens, 4 elements, 2.59 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.59 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.111, None),  # 1: stop
    (1.227, 0.405, (1.544, 56)),
    (8.624, 0.384, None),
    (-1.904, 0.363, (1.66, 20.4)),
    (-9.68, 0.449, None),  # 5
    (-6.61, 0.507, (1.544, 56)),
    (-0.728, 0.104, None),
    (2.037, 0.37, (1.544, 56)),
    (0.605, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.56977, 4.0621e-02, 2.7381e-02, -6.1802e-02, -5.9164e-01, 0.0, 0.0, 0.0),
    3: (-90.0, -5.9461e-02, -2.4539e-01, -4.3001e-02, -1.0261e+00, 0.0, 0.0, 0.0),
    4: (5.1726, -2.3752e-01, -2.8608e-01, 4.2319e-01, -4.3566e+00, 8.9928e+00, 0.0, 0.0),
    5: (-4.8144, -1.4837e-01, 5.1023e-02, -6.0251e-01, 1.1833e+00, -1.0829e+00, 8.5499e-01, 0.0),
    6: (37.536, 1.368e-01, -3.2035e-01, 3.8645e-01, -1.6415e-01, -1.7047e-01, 1.1964e-01, 0.0),
    7: (-4.0602, -2.41e-01, 3.9719e-01, -7.8259e-01, 1.4077e+00, -1.2771e+00, 5.2563e-01, -7.8926e-02),
    8: (-9.5031, -2.6306e-01, -2.0486e-02, 3.9583e-01, -3.8489e-01, 1.7578e-01, -4.0892e-02, 3.8279e-03),
    9: (-3.7613, -2.4718e-01, 1.8698e-01, -1.1059e-01, 4.3786e-02, -6.7643e-03, -1.023e-03, 2.9616e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
