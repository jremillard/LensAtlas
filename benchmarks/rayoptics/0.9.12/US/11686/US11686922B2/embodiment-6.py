"""US11686922B2/embodiment-6: wide-angle lens, 7 elements, 2.9 mm, f/1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.9 / 1.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.953, 0.379, (1.545, 56.1)),  # 1
    (-7.004, 0.119, None),
    (0.0, -0.089, None),  # 3: stop
    (1.819, 0.282, (1.669, 19.5)),
    (1.447, 0.183, None),  # 5
    (5.122, 0.525, (1.544, 56)),
    (-4.855, -0.173, None),
    (0.0, 0.316, None),
    (5.812, 0.261, (1.639, 23.5)),
    (4.27, 0.338, None),  # 10
    (-2.7, 0.561, (1.544, 56)),
    (-1.046, 0.03, None),
    (3.251, 0.328, (1.669, 19.5)),
    (2.234, 0.252, None),
    (1.748, 0.335, (1.566, 37.4)),  # 15
    (0.944, 0.6, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (84.041, 6.6025e-02, -9.5134e-02, 1.8838e-01, -2.1037e-01, 1.3632e-01, -4.6568e-02, 6.1926e-03, 0.0, 0.0),
    2: (0.0, 3.4848e-02, 1.1572e-01, -1.002e-01, -9.982e-02, 2.6292e-01, -1.9618e-01, 5.0068e-02, 0.0, 0.0),
    4: (-2.2301, -2.0801e-01, 1.2427e-01, 1.5231e-01, -8.0757e-01, 1.0917e+00, -6.3396e-01, 1.3057e-01, 0.0, 0.0),
    5: (-1.6361, -2.0577e-01, -1.8553e-01, 1.2035e+00, -2.976e+00, 3.6302e+00, -1.9766e+00, 3.4187e-01, 0.0, 0.0),
    6: (18.511, -1.9108e-02, 1.785e-01, -1.5925e+00, 5.0722e+00, -8.895e+00, 8.0679e+00, -2.9506e+00, 0.0, 0.0),
    7: (-1.801, -2.3939e-01, 5.6395e-01, -2.0608e+00, 4.6055e+00, -5.9694e+00, 4.0937e+00, -1.1663e+00, 0.0, 0.0),
    9: (-10.004, -4.0948e-01, 5.048e-01, -1.9396e+00, 4.2891e+00, -4.9905e+00, 2.9434e+00, -6.7521e-01, 0.0, 0.0),
    10: (-3.7876, -2.3472e-01, 4.4786e-01, -1.9903e+00, 5.0302e+00, -7.8189e+00, 7.699e+00, -4.712e+00, 1.6403e+00, -2.4552e-01),
    11: (-16.248, -1.3018e-01, 7.4031e-01, -1.7604e+00, 2.0396e+00, -8.8182e-01, -5.8602e-01, 8.7618e-01, -3.7385e-01, 5.4274e-02),
    12: (-1.7483, 2.735e-01, -1.1145e+00, 2.9855e+00, -5.564e+00, 6.9376e+00, -5.5711e+00, 2.7348e+00, -7.3907e-01, 8.3675e-02),
    13: (0.0, 2.9595e-01, -8.6085e-01, 1.1097e+00, -1.0286e+00, 7.0337e-01, -3.4579e-01, 1.0973e-01, -1.918e-02, 1.3668e-03),
    14: (0.0, 1.7969e-01, -6.4694e-01, 6.9119e-01, -4.5015e-01, 1.8865e-01, -5.1157e-02, 8.7804e-03, -8.767e-04, 3.8942e-05),
    15: (-10.19, -1.3941e-01, -2.8348e-01, 4.0635e-01, -2.3372e-01, 7.6265e-02, -1.5199e-02, 1.8335e-03, -1.2297e-04, 3.5115e-06),
    16: (-3.2095, -2.912e-01, 1.6874e-01, -5.0359e-02, 7.5078e-03, -1.8637e-04, -1.2773e-04, 2.2756e-05, -1.6981e-06, 4.9902e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
