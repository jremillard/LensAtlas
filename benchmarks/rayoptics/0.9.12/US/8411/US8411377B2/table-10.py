"""US8411377B2/table-10: miniature camera lens, 4 elements, 3.71 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.71 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.062, None),  # 1: stop
    (2.35228, 0.394, (1.53, 55.8)),
    (2.98779, 0.122, None),
    (1.55085, 0.307, (1.53, 55.8)),
    (1.79538, 0.679, None),  # 5
    (-4.4467, 0.904, (1.53, 55.8)),
    (-1.22594, 0.07, None),
    (1.67046, 0.427, (1.65, 21.4)),
    (0.98244, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.914, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.71301, -1.74178e-02, 1.03426e-01, 2.48839e-02, -5.94096e-01, 6.99307e-01, 4.97245e-01, -7.36173e-01),
    3: (-1.0, -4.42725e-01, 5.77351e-01, -3.11675e-01, -5.07007e-01, 4.70876e-01, 4.22237e-01, -6.38966e-02),
    4: (-1.0, -6.14573e-01, 7.91905e-02, 4.22834e-01, -3.01918e-01, -5.02189e-01, 6.13552e-02, 8.54527e-01),
    5: (-1.0, -2.64122e-01, -1.7589e-01, 4.08447e-01, -2.0414e-01, 7.63956e-02, -2.54666e-01, 1.89305e-01),
    6: (-175.618, -9.05403e-02, 1.97882e-01, -3.64373e-01, 2.34801e-01, -5.21143e-02, -6.40847e-03, 4.50485e-03),
    7: (-0.727874, 4.27081e-02, 4.01417e-02, -1.46595e-01, 9.29328e-02, -1.21316e-03, -2.5893e-02, 9.08845e-03),
    8: (-13.4957, -1.12312e-01, -4.59464e-02, 6.67763e-03, 2.31878e-03, 3.8544e-04, 2.50585e-04, -4.26252e-05),
    9: (-4.7301, -1.43307e-01, 3.43014e-02, -7.29121e-03, 1.04921e-03, -1.16891e-05, -3.60619e-05, 9.55771e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
