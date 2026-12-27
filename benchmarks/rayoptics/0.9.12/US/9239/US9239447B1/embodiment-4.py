"""US9239447B1/embodiment-4: miniature camera lens, 6 elements, 3.25 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.25 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.958, 0.307, (1.544, 55.9)),  # 1
    (6.386, 0.019, None),
    (0.0, 0.357, None),  # 3: stop
    (-31.534, 0.543, (1.544, 55.9)),
    (-2.254, 0.328, None),  # 5
    (-1.011, 0.22, (1.65, 21.5)),
    (-2.039, 0.079, None),
    (-3.244, 0.394, (1.65, 21.5)),
    (-3.927, 0.05, None),
    (3.397, 0.649, (1.544, 55.9)),  # 10
    (98.478, 0.05, None),
    (0.955, 0.476, (1.535, 55.7)),
    (0.855, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.0152, -6.7306e-02, 7.1965e-02, -1.2089e+00, 5.0922e+00, -1.2444e+01, 1.5073e+01, -7.2726e+00),
    2: (-25.98, -7.6339e-02, -1.5721e-04, -4.5073e-01, 5.8998e-02, 3.2538e+00, -8.4582e+00, 6.8855e+00),
    4: (-99.0, -1.1747e-01, -1.5372e-01, 1.5794e-01, -7.8969e-01, 9.177e-01, -6.7103e-01, -2.1157e-09),
    5: (4.394, -1.3914e-01, -1.588e-01, 2.332e-01, -2.2279e-01, 9.8433e-02, -1.6554e-02, -1.2672e-02),
    6: (-0.46676, -3.1798e-01, 5.7627e-01, -2.2446e+00, 7.3496e+00, -1.1578e+01, 8.7089e+00, -2.5453e+00),
    7: (0.56162, -6.2993e-03, -2.3603e-01, 5.9948e-01, -6.0101e-01, 3.0581e-01, -9.6591e-02, 2.0798e-02),
    8: (-53.234, -1.7524e-02, 9.7297e-02, -2.9143e-01, 2.4452e-01, -8.1919e-02, -2.6523e-02, 1.9004e-02),
    9: (-17.959, -7.7093e-02, 1.872e-01, -3.5569e-01, 3.4683e-01, -2.0305e-01, 6.4264e-02, -8.1084e-03),
    10: (-10.324, 2.4329e-01, -3.2859e-01, 2.6657e-01, -1.5338e-01, 5.476e-02, -1.0768e-02, 8.8288e-04),
    11: (-98.495, 2.5046e-01, -1.8906e-01, 7.8008e-02, -2.3576e-02, 5.3855e-03, -7.6036e-04, 4.5012e-05),
    12: (-1.4676, -1.8382e-01, 4.0079e-03, 1.5013e-02, -1.4389e-03, -5.7787e-04, 1.1737e-04, -6.0728e-06),
    13: (-1.617, -2.0556e-01, 7.3032e-02, -1.9724e-02, 3.8671e-03, -4.3938e-04, 2.3446e-05, -3.8793e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
