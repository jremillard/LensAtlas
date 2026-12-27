"""US10908391B2/embodiment-12: miniature camera lens, 4 elements, 3.44 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 3.44 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.861, 0.637, (1.582, 30.2)),  # 1
    (6.148, 0.132, None),
    (0.0, 0.409, None),  # 3: stop
    (-2.662, 0.22, (1.688, 18.7)),
    (11.785, 0.159, None),  # 5
    (2.337, 1.368, (1.582, 30.2)),
    (-2.418, 0.369, None),
    (1.613, 0.379, (1.582, 30.2)),
    (1.027, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 0.672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.4424, 3.525e-02, 1.02e-01, -2.9611e-01, 5.0577e-01, -4.83e-01, 2.4389e-01, -5.0957e-02, 0.0, 0.0),
    2: (-99.0, 4.4761e-02, 5.8877e-03, -1.5033e-01, 3.4791e-01, -4.0052e-01, 2.272e-01, -5.3373e-02, 0.0, 0.0),
    4: (3.5947, -1.5635e-01, 4.824e-01, -8.6658e-01, 1.0493e+00, -7.5096e-01, 2.5525e-01, -2.0817e-02, 0.0, 0.0),
    5: (88.509, -3.2664e-01, 7.2727e-01, -1.2039e+00, 1.3955e+00, -1.0194e+00, 4.1211e-01, -6.9201e-02, 0.0, 0.0),
    6: (-1.312, -1.9778e-01, 3.378e-01, -5.3007e-01, 6.2889e-01, -5.2125e-01, 2.8927e-01, -1.0186e-01, 2.0471e-02, -1.7823e-03),
    7: (-5.2982, -1.0527e-01, 1.0885e-01, -8.6975e-02, 4.8347e-02, -1.9922e-02, 7.1061e-03, -1.933e-03, 3.0095e-04, -1.8792e-05),
    8: (-3.5065, -3.2055e-01, 1.7087e-01, -3.0914e-02, -4.1469e-02, 4.2346e-02, -1.8807e-02, 4.6184e-03, -6.1348e-04, 3.4578e-05),
    9: (-1.639, -3.552e-01, 2.9134e-01, -1.7581e-01, 7.5773e-02, -2.257e-02, 4.5066e-03, -5.7235e-04, 4.1474e-05, -1.2966e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
