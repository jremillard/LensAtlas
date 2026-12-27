"""US9804361B2/embodiment-2: miniature camera lens, 4 elements, 1.476 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.476 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-71.17320171, 0.543, (1.544, 56.09)),  # 1
    (2.004857898, 2.004, None),
    (2.511953655, 1.97, (1.642, 22.46)),
    (4.261245264, 0.36, None),
    (0.0, 0.214, None),  # 5: stop
    (4.483300468, 1.6, (1.544, 56.09)),
    (-0.802964898, 0.267, None),
    (-0.565824898, 0.687, (1.642, 22.46)),
    (-0.851119115, 0.025, None),
    (0.0, 0.7, (1.517, 64.13)),  # 10
    (0.0, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (90.0, 1.989971e-03, 2.221009e-05, -3.516177e-06, 9.10112e-08),
    2: (-0.6, -2.638123e-02, 2.741218e-03, -1.731701e-04, -2.720129e-06),
    3: (0.1443372, -1.404343e-02, 2.517781e-03, -5.397262e-04, 3.267399e-05),
    4: (-39.04987, 7.950973e-02, 1.919216e-02, -3.798488e-02, 2.555043e-02),
    6: (-64.77464, 5.664874e-02, -3.199162e-02, 1.253943e-02, -1.402971e-03),
    7: (-2.683998, -9.928432e-03, 4.555401e-02, -7.260194e-02, 2.036139e-02),
    8: (-2.077862, 9.165974e-02, -2.324906e-02, -2.539786e-02, 6.510477e-03),
    9: (-1.779174, 2.571165e-02, 2.763049e-03, 6.910701e-04, -2.631213e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
