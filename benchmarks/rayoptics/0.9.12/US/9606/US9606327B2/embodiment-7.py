"""US9606327B2/embodiment-7: wide-angle lens, 6 elements, 1.12 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.12 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.615, 0.8, (1.544, 55.9)),  # 1
    (0.817, 1.701, None),
    (6.513, 0.976, (1.639, 23.5)),
    (-3.732, 0.181, None),
    (4.885, 0.414, (1.544, 55.9)),  # 5
    (-9.93, 0.064, None),
    (0.0, 0.091, None),  # 7: stop
    (-910.21, 0.692, (1.544, 55.9)),
    (-0.693, 0.05, None),
    (-0.731, 0.3, (1.639, 23.5)),  # 10
    (-7.259, 0.2, None),
    (1.61, 0.688, (1.544, 55.9)),
    (14.124, 0.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.1, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.568, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.497, -1.5743e-03, 7.0097e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.5308, 1.1653e-01, -2.3029e-02, 1.0164e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, -3.7305e-03, -8.2538e-03, 5.5964e-03, -1.6835e-03, 0.0, 0.0, 0.0),
    4: (-46.436, -3.4455e-03, 3.1833e-03, -5.2244e-03, 0.0, 0.0, 0.0, 0.0),
    5: (2.384, 1.1228e-01, -2.2848e-01, 1.2155e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-99.0, 7.1245e-03, -2.7917e-01, 5.5012e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-48.378, -9.5593e-02, 5.3875e-01, -5.4335e+00, 3.3719e+00, 0.0, 0.0, 0.0),
    9: (-1.4886, 3.042e-01, -4.2475e+00, 1.0014e+01, -1.1406e+01, 0.0, 0.0, 0.0),
    10: (-5.8094, -9.2912e-01, 2.5855e+00, -2.3637e+01, 1.2839e+02, -3.8805e+02, 6.1104e+02, -3.9454e+02),
    11: (-1.0, -9.4608e-02, -1.4802e-01, 1.834e+00, -4.2559e+00, 5.0183e+00, -3.0487e+00, 7.3584e-01),
    12: (-1.7344, -3.124e-01, 3.4287e-01, -3.3751e-01, 2.514e-01, -1.1648e-01, 2.8936e-02, -2.9648e-03),
    13: (-99.0, 9.3959e-02, -2.0282e-01, 1.8442e-01, -1.0971e-01, 4.1245e-02, -8.6241e-03, 7.3432e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
