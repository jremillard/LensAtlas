"""US8947790B2/embodiment-3: miniature camera lens, 5 elements, 3.33 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.33 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.179, None),  # 1: stop
    (1.644, 0.443, (1.572, 56)),
    (2.62, 0.093, None),
    (1.974, 0.341, (1.572, 56)),
    (2.435, 0.287, None),  # 5
    (-738.441, 0.432, (1.572, 56)),
    (-3.971, 0.426, None),
    (-6.112, 0.496, (1.65, 21.4)),
    (11.595, 0.05, None),
    (1.685, 0.978, (1.544, 55.9)),  # 10
    (1.442, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.168, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.14173, -1.4759e-02, 7.8618e-02, -1.9308e-01, 3.3018e-01, -2.8297e-01, 1.4322e-01, -6.9051e-07),
    3: (-21.717, -3.8527e-02, -1.1428e-01, 7.1873e-01, -1.4257e+00, 1.3391e+00, -2.0797e-01, 1.0587e-06),
    4: (-1.8679, -2.3609e-01, -5.4602e-02, 5.9004e-01, -1.1536e+00, 1.0406e+00, -2.097e-01, -1.0539e-06),
    5: (-1.3934, -8.5611e-02, -1.7608e-01, 2.2556e-01, -7.7817e-02, -2.7377e-01, 2.407e-01, 4.4987e-06),
    6: (-30.0, -2.6367e-02, -2.0196e-01, -2.4407e-01, 2.059e+00, -5.0196e+00, 5.315e+00, -1.9761e+00),
    7: (-30.0, -5.8584e-02, -8.2091e-02, -5.8696e-01, 1.9152e+00, -2.6556e+00, 1.7546e+00, -3.8926e-01),
    8: (5.0, 2.8145e-01, -6.2529e-01, 5.7068e-01, -4.1301e-01, 1.5241e-01, -2.5786e-02, 5.9081e-03),
    9: (-30.0, 8.3982e-02, -1.5592e-01, 9.2561e-02, -3.8724e-02, 1.2083e-02, -2.1757e-03, 1.5739e-04),
    10: (-1.2604, -3.4077e-01, 2.0024e-01, -7.188e-02, 1.6736e-02, -2.4289e-03, 1.9959e-04, -7.1869e-06),
    11: (-2.71, -1.5331e-01, 8.6e-02, -3.8494e-02, 1.132e-02, -1.9603e-03, 1.7955e-04, -6.7015e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
