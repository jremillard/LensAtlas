"""US9753254B2/embodiment-2: miniature camera lens, 4 elements, 7.03 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.03 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.055, 0.845, (1.544, 55.9)),  # 1
    (-10.207, 0.148, None),
    (0.0, 0.243, None),  # 3: stop
    (-1.787, 0.25, (1.639, 23.5)),
    (-5.857, 1.352, None),  # 5
    (-19.681, 0.508, (1.639, 23.5)),
    (-4.867, 1.182, None),
    (4.826, 0.272, (1.544, 55.9)),
    (2.111, 0.4, None),
    (0.0, 0.5, (1.517, 64.2)),  # 10
    (0.0, 1.199, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6497, 2.2976e-02, 9.7564e-04, 7.0973e-04, 1.1924e-04, -6.5203e-05, 0.0),
    2: (-24.566, 1.7781e-02, 1.3317e-03, -2.2433e-03, -4.9885e-04, 3.3772e-04, 0.0),
    4: (-1.0148, 3.7108e-01, -3.7797e-01, 2.9617e-01, -1.5239e-01, 3.5831e-02, 0.0),
    5: (-90.0, 2.8788e-01, -2.2844e-01, 1.2343e-01, -2.6923e-02, -1.1434e-02, 7.2199e-03),
    6: (-90.0, 5.4143e-03, -1.9638e-02, 7.7725e-04, -2.9101e-03, 3.178e-03, -1.471e-03),
    7: (-0.10287, -1.108e-02, -8.2367e-03, -5.3901e-03, 3.3907e-03, -8.5369e-04, -8.4646e-05),
    8: (-90.0, -1.2974e-01, 1.9217e-02, 3.2823e-03, -2.1164e-03, 6.1922e-04, -7.656e-05),
    9: (-12.325, -8.4553e-02, 1.7853e-02, 8.4532e-04, -1.2377e-03, 2.877e-04, -2.4626e-05),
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
