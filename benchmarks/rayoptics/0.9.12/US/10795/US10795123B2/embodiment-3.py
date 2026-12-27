"""US10795123B2/embodiment-3: wide-angle lens, 6 elements, 1.11 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.11 / 1.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.677, 1.25, (1.806, 40.7)),  # 1
    (4.785, 2.6, None),
    (-9.734, 1.799, (1.544, 56)),
    (3.672, 2.95, None),
    (-33.22, 3.484, (1.669, 19.5)),  # 5
    (-5.054, 2.204, None),
    (0.0, 0.081, None),  # 7: stop
    (3.647, 3.085, (1.544, 56)),
    (-1.146, 0.03, (1.485, 53.2)),
    (-1.166, 0.639, (1.669, 19.5)),  # 10
    (-2.665, 1.025, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 1.154, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-99.0, 1.1118e-02, -8.1204e-04, 4.0026e-05, -1.3199e-06, 1.7939e-08),
    4: (-1.0166, 2.4142e-02, -2.2362e-04, -4.4367e-04, 3.7059e-05, -8.2585e-07),
    5: (99.0, -1.217e-03, -1.6025e-05, -1.7877e-07, 1.6693e-06, 0.0),
    6: (-1.9916, 4.3732e-04, 2.8503e-05, 2.9292e-06, 1.0212e-06, 0.0),
    8: (-2.5858, 1.4357e-02, -3.2525e-03, 3.1849e-03, -9.89e-04, 0.0),
    9: (-0.43412, -2.5104e-01, 3.3742e-01, -7.909e-02, -5.8084e-02, 2.5476e-02),
    10: (-0.47674, -1.4888e-01, 1.425e-01, -1.5477e-02, -2.4926e-02, 9.3746e-03),
    11: (-1.1811, -3.8271e-03, 9.3515e-03, -1.5086e-03, 1.7255e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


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
