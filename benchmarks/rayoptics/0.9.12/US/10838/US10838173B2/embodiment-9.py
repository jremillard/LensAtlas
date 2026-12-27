"""US10838173B2/embodiment-9: miniature camera lens, 7 elements, 4.21 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.21 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.317, None),  # 1: stop
    (2.203, 0.51, (1.545, 56.1)),
    (17.572, 0.03, None),
    (2.152, 0.22, (1.669, 19.5)),
    (1.56, 0.41, None),  # 5
    (0.0, 0.12, None),
    (8.166, 0.25, (1.544, 56)),
    (4.529, 0.118, None),
    (5.288, 0.784, (1.544, 56)),
    (-5.354, 0.19, None),  # 10
    (-1.375, 0.315, (1.639, 23.5)),
    (-1.926, 0.039, None),
    (1.426, 0.358, (1.544, 56)),
    (1.919, 0.7, None),
    (1.977, 0.421, (1.534, 55.9)),  # 15
    (1.254, 0.55, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.43603, -8.6078e-04, -1.5622e-03, -1.364e-03, -8.9686e-03, 1.0946e-02, -5.3168e-03, 0.0),
    3: (-86.633, -2.7986e-03, 2.8061e-02, -5.1629e-02, 3.4975e-02, -1.3954e-02, 1.3206e-03, 0.0),
    4: (-12.986, 6.4e-02, -8.1243e-02, 7.6589e-02, -5.0338e-02, 1.5271e-02, -5.6196e-04, 0.0),
    5: (-2.9712, -7.9583e-03, 1.6407e-02, 1.5592e-02, -3.0302e-02, 1.5174e-02, -1.9353e-03, 0.0),
    7: (30.847, -1.0897e-01, 8.947e-02, -1.9418e-01, 1.831e-01, -8.8826e-02, 1.8205e-02, 0.0),
    8: (-90.0, -6.8578e-02, 1.2515e-02, -9.6222e-02, 6.4403e-02, 2.9721e-03, -5.795e-03, 0.0),
    9: (-5.9681, -1.1379e-01, 1.4808e-01, -2.3536e-01, 1.6523e-01, -4.8407e-02, 4.9727e-03, 0.0),
    10: (-0.81654, -1.8899e-01, 2.3483e-01, -1.7323e-01, 6.4783e-02, -1.2178e-02, 1.0679e-03, 0.0),
    11: (-2.4569, -1.4268e-01, 3.0314e-01, -2.8978e-01, 1.6302e-01, -5.048e-02, 7.8417e-03, -4.7156e-04),
    12: (-0.65119, -7.4429e-02, 1.7489e-01, -1.5784e-01, 8.4904e-02, -2.4019e-02, 3.2914e-03, -1.7109e-04),
    13: (-4.6522, 4.549e-02, -5.5448e-02, 1.5762e-02, -3.8396e-03, 6.4855e-04, -2.5951e-05, -2.7816e-06),
    14: (-0.61048, 9.2267e-03, -5.2485e-02, 1.8645e-02, -3.5852e-03, 4.2641e-04, -3.0836e-05, 9.9335e-07),
    15: (-12.847, -1.6758e-01, 4.5464e-02, -1.5484e-03, -1.2511e-03, 2.4032e-04, -1.7695e-05, 4.6892e-07),
    16: (-5.5055, -1.1198e-01, 3.9662e-02, -1.0003e-02, 1.6037e-03, -1.4862e-04, 7.4967e-06, -1.6767e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
