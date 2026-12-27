"""US8089698B1/embodiment-5: wide-angle lens, 4 elements, 0.71 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.71 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.1128, 0.93, (1.53, 55.8)),  # 1
    (0.69107, 1.582, None),
    (2.31538, 1.992, (1.65, 21.4)),
    (13.0222, 0.35, None),
    (0.0, 0.092, None),  # 5: stop
    (3.7539, 0.934, (1.514, 56.8)),
    (-5.1895, 0.157, None),
    (2.50629, 1.165, (1.514, 56.8)),
    (-1.15382, 0.401, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.8387, -1.29046e-03, 2.71881e-05, 3.46633e-07, -1.30291e-08),
    2: (-0.913344, -5.25002e-02, -3.87011e-03, 1.34614e-03, -5.68714e-04),
    3: (-0.971656, 4.16563e-03, 4.22049e-03, -7.24911e-05, 3.51896e-05),
    4: (-1.0, 7.3323e-02, -6.4645e-03, -1.60199e-03, 1.55698e-02),
    6: (1.7456, -2.93881e-03, 1.35619e-02, -1.13457e-02, 3.62561e-03),
    7: (-1.0, -1.44845e-01, -3.47571e-02, 6.01209e-02, -1.15071e-02),
    8: (-1.0, -1.71334e-01, 9.30001e-02, -1.04509e-01, 2.27174e-02),
    9: (-0.558748, 2.08024e-01, -2.4951e-02, -2.93697e-02, 9.77848e-03),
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
