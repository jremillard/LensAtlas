"""US8736984B1/embodiment-6: miniature camera lens, 5 elements, 2.4 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.4 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.043, None),  # 1: stop
    (1.117, 0.516, (1.535, 55.7)),
    (105.583, 0.111, None),
    (4.851, 0.2, (1.634, 23.8)),
    (1.414, 0.19, None),  # 5
    (-4.164, 0.269, (1.535, 55.7)),
    (-0.771, 0.094, None),
    (-0.488, 0.23, (1.634, 23.8)),
    (-0.651, 0.03, None),
    (1.115, 0.431, (1.535, 55.7)),  # 10
    (0.665, 0.406, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17054, -4.838e-02, 1.4494e-01, -2.2044e+00, 6.2801e+00, -8.8733e+00, -7.831e+00, 0.0),
    3: (50.0, -4.8943e-01, -5.0622e-01, -6.8739e-01, 1.0068e+00, 2.6806e+00, -6.1756e+00, 0.0),
    4: (-22.068, -1.1033e+00, -8.5134e-01, 5.1565e-01, -6.8162e-01, 3.0547e+01, -3.8423e+01, 0.0),
    5: (-6.9482, -3.1171e-01, -5.4968e-01, -3.5896e-01, 8.6168e+00, -3.1964e+01, 3.7944e+01, -1.8482e+01),
    6: (-18.885, -1.6223e-02, -1.0249e+00, 6.2046e+00, -7.1275e+00, -1.9058e+01, 3.6872e+01, 0.0),
    7: (-4.2636, 1.4572e-01, -4.624e-01, 3.5115e+00, -4.4962e+00, 5.2491e+00, -5.5174e+00, 1.5195e+01),
    8: (-4.3834, 9.1175e-01, -9.7392e-01, 3.9499e+00, -1.7933e+01, 3.816e+01, -3.9044e+01, -3.3764e-01),
    9: (-4.6331, -1.1822e-01, 2.1791e+00, -5.3415e+00, 8.6308e+00, -8.5135e+00, 3.7306e+00, -6.7876e-01),
    10: (-7.131, -1.4359e+00, 3.8704e+00, -7.8978e+00, 1.0973e+01, -8.9475e+00, 3.8502e+00, 0.0),
    11: (-5.273, -6.3299e-01, 1.2363e+00, -1.968e+00, 2.0604e+00, -1.3329e+00, 4.7719e-01, -7.1456e-02),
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
