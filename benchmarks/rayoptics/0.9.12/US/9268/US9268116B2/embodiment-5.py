"""US9268116B2/embodiment-5: miniature camera lens, 6 elements, 4.23 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.23 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.255, None),  # 1: stop
    (1.863, 0.637, (1.565, 58)),
    (16.48, 0.136, None),
    (-3.699, 0.265, (1.64, 23.3)),
    (-9.108, 0.269, None),  # 5
    (3.562, 0.31, (1.64, 23.3)),
    (2.924, 0.24, None),
    (30.082, 0.547, (1.544, 55.9)),
    (44.099, 0.211, None),
    (538.276, 0.793, (1.535, 55.7)),  # 10
    (-1.255, 0.242, None),
    (-6.663, 0.521, (1.535, 55.7)),
    (1.303, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.339, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.179, 1.8997e-01, -2.0479e-01, 2.2008e-01, -1.7906e-01, 8.1513e-02, -2.0169e-02),
    3: (-1.0, -4.0974e-02, -4.4069e-02, 1.2524e-01, -2.0961e-01, 1.5799e-01, -4.4418e-02),
    4: (0.1549, 2.9946e-02, 1.2517e-02, 6.8847e-02, -1.6697e-01, 1.5135e-01, -4.4023e-02),
    5: (-30.0, 1.6699e-02, 6.6057e-02, -3.0921e-02, -4.7229e-02, 6.331e-02, -2.4196e-02),
    6: (2.9311, -1.6008e-01, 3.2536e-02, -8.0284e-02, 6.8813e-02, -6.8723e-02, 2.591e-02),
    7: (2.9615, -1.283e-01, 8.5333e-03, -7.1691e-03, -3.7846e-03, 1.1377e-03, 1.8563e-03),
    8: (0.0, -5.7826e-02, -1.9372e-02, 2.9702e-02, -7.241e-03, 3.1294e-03, -9.7049e-04),
    9: (-1.0, -5.5815e-02, -4.2413e-02, -8.1273e-03, 1.8987e-02, -2.195e-03, -4.303e-04),
    10: (-1.0, 2.4631e-02, 1.1906e-02, -6.2686e-02, 4.3251e-02, -1.2796e-02, 1.3718e-03),
    11: (-5.4952, -3.9834e-02, 8.918e-02, -4.4441e-02, 1.0904e-02, -1.3997e-03, 7.1585e-05),
    12: (0.01988, -6.397e-02, 1.443e-03, 1.1069e-02, -2.8298e-03, 2.0593e-04, 1.7012e-07),
    13: (-7.3852, -5.4708e-02, 1.6697e-02, -3.7696e-03, 5.311e-04, -4.511e-05, 1.7948e-06),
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
