"""US9753247B2/embodiment-6: miniature camera lens, 4 elements, 4.08 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.08 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.532, 0.454, (1.535, 55.7)),  # 1
    (100.0, 0.003, None),
    (0.0, 0.05, None),  # 3: stop
    (9.714, 0.84, (1.65, 21.4)),
    (2.618, 0.777, None),  # 5
    (4.8, 0.511, (1.535, 56.3)),
    (30.347, 0.287, None),
    (-46.893, 0.928, (1.535, 55.7)),
    (2.186, 0.25, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.5847, 1.5581e-01, -1.0813e-01, 8.1619e-02, -3.0901e-01, 2.384e-01, 2.3631e-01, -3.4262e-01),
    2: (-1.0, -2.4072e-01, 4.4239e-01, -6.5021e-01, 3.9893e-01, 1.2284e-01, 9.7209e-02, -4.9082e-01),
    4: (-1.0, -1.9147e-01, 3.6754e-01, -4.2812e-01, 5.2865e-01, -5.05e-01, 1.5255e-01, 2.2602e-01),
    5: (1.3823, -1.1428e-02, 1.0234e-01, -1.2337e-01, 1.4744e-01, -3.9448e-02, 2.6958e-01, -3.3504e-01),
    6: (11.899, -4.1887e-02, -1.0293e-01, 1.1516e-01, -7.7673e-02, 0.0, 0.0, 0.0),
    7: (-20.0, -1.0408e-01, 4.3243e-02, -4.4363e-02, 1.7864e-02, -6.6637e-03, -4.3023e-05, 0.0),
    8: (-20.0, -3.3494e-01, 3.1993e-01, -2.9675e-01, 1.3827e-01, -2.0344e-02, -1.4747e-03, 0.0),
    9: (-0.30508, -2.7442e-01, 2.0101e-01, -1.0681e-01, 3.0011e-02, -4.1863e-03, 2.2733e-04, 0.0),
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
