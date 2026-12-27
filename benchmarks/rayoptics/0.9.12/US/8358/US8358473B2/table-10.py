"""US8358473B2/table-10: miniature camera lens, 4 elements, 3.33 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.33 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.45136, 0.438, (1.544, 55.9)),  # 1
    (-38.61, 0.004, None),
    (0.0, 0.077, None),  # 3: stop
    (2.64689, 0.23, (1.65, 21.4)),
    (1.32146, 0.527, None),  # 5
    (-2.14713, 0.488, (1.544, 55.9)),
    (-1.86978, 0.541, None),
    (1.15247, 0.59, (1.535, 56.3)),
    (1.01295, 0.6, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.367979, 6.94373e-03, -4.72389e-02, 1.14364e-01, -2.80084e-01, 0.0, 0.0),
    2: (-70.3192, -7.62775e-02, 2.39718e-01, -7.12219e-01, 5.21979e-01, 0.0, 0.0),
    4: (-35.998, 6.0308e-02, -1.64776e-02, -1.4161e-02, -1.61531e-01, 0.0, 0.0),
    5: (1.90425, -2.44677e-01, 3.17974e-01, -9.42666e-01, 1.40655e+00, -1.96482e+00, 0.0),
    6: (-1.63603, -3.11333e-01, 1.9551e-01, -4.61335e-01, 1.34454e-01, 7.96772e-01, 0.0),
    7: (-0.00051997, -4.59108e-01, 6.05835e-01, -7.60033e-01, 4.03991e-01, 0.0, 0.0),
    8: (-4.71886, -2.45437e-01, 1.1192e-01, -2.13107e-02, 1.41859e-04, 6.38335e-04, -7.21936e-05),
    9: (-3.93956, -1.52632e-01, 6.81965e-02, -2.57787e-02, 6.48915e-03, -1.01321e-03, 7.8463e-05),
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
