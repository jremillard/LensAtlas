"""US9366847B2/embodiment-4: miniature camera lens, 7 elements, 4.95 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.95 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.256, None),  # 1: stop
    (2.642, 0.539, (1.544, 55.9)),
    (-101.612, 0.05, None),
    (4.269, 0.156, (1.639, 23.5)),
    (2.126, 0.052, None),  # 5
    (2.199, 0.303, (1.639, 23.5)),
    (2.433, 0.548, None),
    (-124.15, 1.626, (1.544, 55.9)),
    (-1.545, 0.072, None),
    (-1.166, 0.32, (1.639, 23.5)),  # 10
    (-1.542, 0.129, None),
    (-4.001, 0.4, (1.607, 26.6)),
    (-4.432, 0.626, None),
    (4.829, 0.688, (1.535, 55.7)),
    (1.539, 0.75, None),  # 15
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1984, 1.8254e-02, 7.4376e-03, -1.6497e-03, 2.1642e-03, 4.551e-04, -6.3006e-04, 3.3833e-04),
    3: (-21.0, 5.8522e-03, 2.0056e-02, -1.4594e-02, 4.2827e-03, 1.7723e-03, -9.5401e-04, 4.366e-05),
    4: (-4.9539, -1.4416e-02, 1.0732e-02, -1.9617e-02, 8.112e-03, -1.4627e-03, -3.7899e-04, -2.4478e-04),
    5: (-2.0, -3.2867e-02, 5.1758e-03, -6.143e-03, -3.7714e-03, 7.2644e-03, -2.9023e-03, 5.0082e-04),
    6: (-1.073872, -6.9502e-02, 2.3333e-02, -2.3749e-02, 1.6324e-02, -4.1381e-03, 1.8113e-03, -6.8967e-04),
    7: (-0.935942, -5.7246e-02, 1.5067e-02, -1.0411e-02, 7.5888e-03, -4.1515e-04, -2.9198e-04, -1.3612e-04),
    8: (-2.0, -2.4257e-02, 6.347e-03, -2.8602e-02, 4.2214e-02, -3.5163e-02, 1.5258e-02, -2.4925e-03),
    9: (-4.1892, -6.9393e-03, -3.0051e-02, 1.5502e-02, -5.6934e-03, 1.5975e-03, -3.363e-04, 4.5399e-05),
    10: (-3.4337, 1.0999e-01, -8.6853e-02, 4.1811e-02, -1.547e-02, 3.5363e-03, -3.5931e-04, 5.1908e-06),
    11: (-4.6426, 7.5494e-02, -3.408e-02, 1.0509e-02, -4.0222e-03, 8.2851e-04, -6.3399e-05, 7.0454e-07),
    12: (-21.0, -1.311e-02, 4.1663e-03, -2.5839e-03, 1.6573e-03, -9.4246e-04, 2.0555e-04, -1.4473e-05),
    13: (0.6638, -1.3679e-02, 6.0142e-03, 4.9766e-04, -4.2592e-04, 1.0662e-04, -1.3798e-05, 7.2597e-07),
    14: (-11.056, -1.0199e-01, 2.2107e-02, -2.0722e-03, 9.7566e-05, -3.2568e-06, 1.8356e-07, -6.7482e-09),
    15: (-5.1433, -4.6717e-02, 1.2403e-02, -2.3856e-03, 3.1173e-04, -2.695e-05, 1.3335e-06, -2.7588e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
