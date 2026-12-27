"""US9857559B2/embodiment-10: miniature camera lens, 6 elements, 4.85 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.85 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.316, None),  # 1: stop
    (1.741, 0.616, (1.544, 55.9)),
    (-22.152, 0.094, None),
    (-30.338, 0.245, (1.64, 23.3)),
    (4.62, 0.489, None),  # 5
    (-9.153, 0.47, (1.544, 55.9)),
    (-11.47, 0.701, None),
    (-1.429, 0.261, (1.64, 23.3)),
    (-1.506, 0.02, None),
    (2.507, 0.608, (1.544, 55.9)),  # 10
    (4.119, 0.919, None),
    (-2.966, 0.349, (1.64, 23.3)),
    (40.023, 0.25, None),
    (0.0, 0.248, (1.517, 64.2)),
    (0.0, 0.196, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.19874, 1.6992e-03, -8.6575e-03, 3.9198e-02, -8.4097e-02, 8.1967e-02, -3.6456e-02),
    3: (-1.0, -8.6921e-02, 1.4011e-01, -4.3001e-02, -1.5868e-01, 1.9121e-01, -7.1793e-02),
    4: (-50.0, -1.858e-01, 3.6387e-01, -2.8759e-01, 5.5728e-03, 1.6116e-01, -7.3135e-02),
    5: (-30.729, -8.2305e-02, 2.2441e-01, -1.8975e-01, 6.8894e-02, 3.7131e-02, -6.0985e-03),
    6: (-1.0, -1.1346e-01, -2.458e-02, -3.7457e-03, 3.7163e-02, -7.5224e-02, 5.3857e-02),
    7: (-26.703, -5.7516e-02, -4.689e-02, 9.3117e-03, 3.164e-03, -4.5081e-03, 3.0069e-03),
    8: (-2.9843, 2.4193e-01, -4.8839e-01, 4.7021e-01, -3.3811e-01, 1.3801e-01, -2.2905e-02),
    9: (-0.18604, 1.4465e-01, -1.6127e-01, 1.311e-01, -8.3386e-02, 3.1585e-02, -4.7021e-03),
    10: (-11.315, -1.669e-01, 1.123e-01, -5.1886e-02, 1.1427e-02, -1.8534e-03, -5.0751e-04),
    11: (-35.618, -4.7542e-02, -2.4636e-03, 2.8646e-02, -1.956e-02, 4.4047e-03, -3.4496e-04),
    12: (-12.753, -5.95e-02, 2.5898e-02, -2.4445e-03, -3.5334e-04, -9.1457e-05, -1.9867e-05),
    13: (50.0, -3.532e-02, 9.7534e-03, -1.9535e-03, 3.1454e-04, -7.1451e-05, 4.4475e-06),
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
