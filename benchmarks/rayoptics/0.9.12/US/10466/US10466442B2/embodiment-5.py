"""US10466442B2/embodiment-5: telephoto lens, 4 elements, 3.11 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 690.0
STOP = 1
EPD = 3.11 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.017, None),  # 1: stop
    (0.0, 0.299, (1.451, 67.8)),
    (0.0, 0.017, None),
    (0.0, 0.38, (1.508, 64.2)),
    (0.0, 0.092, None),  # 5
    (1.038, 0.767, (1.535, 56)),
    (-1.696, 0.194, None),
    (-1.211, 0.288, (1.634, 20.4)),
    (1.396, 0.223, None),
    (0.526, 0.288, (1.634, 20.4)),  # 10
    (0.461, 0.584, None),
    (-2.922, 0.532, (1.634, 20.4)),
    (-0.91, 0.23, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.78861, 5.3901e-02, 1.1808e-02, 0.0, 0.0, 0.0),
    7: (-25.415, 2.1431e-01, -2.1991e-01, 1.3024e-01, 0.0, 0.0),
    8: (-22.941, 5.6531e-01, -6.2335e-01, 6.4813e-01, 0.0, 0.0),
    9: (1.9982, -8.4112e-01, 3.927e+00, -1.0189e+01, 1.3926e+01, 0.0),
    10: (-3.2627, -2.3848e-01, -6.7927e+00, 1.8259e+01, -2.2727e+01, 0.0),
    11: (-0.33468, -1.6531e+00, -6.5937e+00, 3.5244e+01, -6.8566e+01, 0.0),
    12: (-52.473, -2.2213e-01, 5.5467e-01, -3.6144e-01, 5.262e+00, -7.0839e+00),
    13: (-4.3942, -7.1851e-01, 8.9082e-01, -1.8097e+00, 2.5076e+00, -6.6706e-01),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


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
