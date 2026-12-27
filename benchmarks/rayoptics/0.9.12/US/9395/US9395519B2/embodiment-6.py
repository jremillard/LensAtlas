"""US9395519B2/embodiment-6: miniature camera lens, 6 elements, 5.09 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.09 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.395, None),  # 1: stop
    (2.066, 0.481, (1.544, 55.9)),
    (4.05, 0.22, None),
    (4.189, 0.536, (1.544, 55.9)),
    (-6.048, 0.05, None),  # 5
    (-9.576, 0.322, (1.639, 23.5)),
    (4.001, 0.415, None),
    (21.87, 0.8, (1.639, 23.5)),
    (30.125, 0.539, None),
    (6.152, 0.724, (1.544, 55.9)),  # 10
    (-2.206, 0.332, None),
    (-2.715, 0.43, (1.544, 55.9)),
    (2.35, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.392, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.44801, -1.2204e-02, -2.2567e-03, -3.0392e-03, 1.3542e-03, 0.0, 0.0),
    3: (7.0126, -4.2678e-02, -8.5705e-03, 6.3871e-03, 0.0, 0.0, 0.0),
    4: (-42.914, 1.6566e-02, -7.4744e-02, 5.3438e-02, -1.486e-02, 0.0, 0.0),
    5: (-37.07, -2.2633e-02, -1.7651e-02, -6.4789e-03, 1.0427e-02, -3.7063e-03, 0.0),
    6: (-89.992, 1.8004e-02, 1.2179e-02, -5.3442e-02, 3.6053e-02, -6.7525e-03, 0.0),
    7: (4.5837, -6.0195e-03, 2.5721e-02, -3.2083e-02, 1.2864e-02, 0.0, 0.0),
    8: (67.878, -5.8345e-02, 2.6571e-02, -7.7902e-03, 2.8116e-04, 0.0, 0.0),
    9: (-39.939, -6.4335e-02, 1.947e-02, -4.3003e-03, 1.5887e-03, -2.4261e-04, 0.0),
    10: (-90.0, 1.9084e-02, -1.5128e-02, 3.8619e-03, -1.8349e-03, 4.149e-04, -2.8595e-05),
    11: (-8.7895, 2.2891e-02, 1.9838e-02, -1.4747e-02, 3.6089e-03, -3.9937e-04, 1.6842e-05),
    12: (-0.18394, 9.9049e-03, 8.8569e-04, 9.3972e-04, -1.987e-04, 1.1865e-05, 0.0),
    13: (-14.255, -2.9962e-02, 7.3102e-03, -1.5144e-03, 1.7208e-04, -9.6939e-06, 2.1755e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
