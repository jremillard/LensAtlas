"""US8780466B2/embodiment-10: miniature camera lens, 5 elements, 1.99 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.99 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.041, None),  # 1: stop
    (1.357, 0.329, (1.53, 55.8)),
    (7.712, 0.082, None),
    (-81.593, 0.225, (1.614, 25.6)),
    (-62.893, 0.097, None),  # 5
    (-2.999, 0.404, (1.53, 55.8)),
    (-0.762, 0.14, None),
    (-0.441, 0.24, (1.632, 23.4)),
    (-0.792, 0.03, None),
    (0.495, 0.285, (1.53, 55.8)),  # 10
    (0.468, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6424, -5.6044e-02, -2.2716e-01, -2.4735e+00, 8.6623e+00, -1.4737e+01, -1.4416e+01, 0.0),
    3: (-7.6158, -9.7675e-01, -2.344e-02, 9.038e-01, -7.6015e+00, 6.7914e+00, 4.3804e+01, 0.0),
    4: (-90.0, -1.123e+00, -5.5325e-01, 3.0109e+00, -2.8416e+00, 8.8229e+00, -8.6573e-01, 0.0),
    5: (20.0, -5.1936e-01, 6.8929e-02, -1.5402e-01, -1.6356e+00, -2.8329e+00, 1.152e+00, 0.0),
    6: (15.411, -1.9372e-01, -2.4881e-01, 1.6647e-01, 5.0346e-01, 4.4512e-01, -2.7363e+00, -1.7344e+00),
    7: (-0.20319, -8.6453e-02, 5.0158e-01, -6.1716e-01, 1.5028e+00, 4.7969e+00, -3.2723e-01, 0.0),
    8: (-3.5053, -3.8858e-01, -4.7131e-01, 1.9316e+00, -8.452e-01, 1.7802e+00, 2.5411e+00, -4.5935e+00),
    9: (-0.85542, 6.4628e-01, -8.9112e-01, 2.95e-01, 7.7253e-01, 2.2272e-01, -1.4359e-01, 8.2825e-02),
    10: (-3.4917, -4.3961e-01, 5.6183e-02, -1.4232e-01, 1.4094e-02, 1.1582e-01, 1.6694e-01, -1.3766e-01),
    11: (-2.6038, -3.9212e-01, 1.9051e-01, -5.9361e-02, -1.945e-03, -1.7536e-03, 3.5573e-03, 0.0),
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
