"""US10288845B2/embodiment-12: camera lens, 5 elements, 12.01 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 12.01 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.03, 2.605, (1.545, 56)),  # 1
    (19.365, 0.109, None),
    (0.0, 0.423, None),  # 3: stop
    (-9.028, 0.35, (1.639, 23.5)),
    (3.128, 0.055, None),  # 5
    (2.367, 0.695, (1.544, 56)),
    (3.711, 0.64, None),
    (10.648, 0.35, (1.544, 56)),
    (4.058, 0.055, None),
    (3.415, 0.57, (1.66, 20.4)),  # 10
    (11.771, 0.5, None),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.089, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.04995, -2.1814e-03, 1.5059e-03, -1.0183e-03, 3.5772e-04, -7.1581e-05, 7.4335e-06, -3.2276e-07),
    2: (-78.34, 1.0433e-02, -9.6042e-03, 7.3861e-03, -3.2606e-03, 5.8648e-04, -4.43e-06, -6.8985e-06),
    4: (-24.11, 1.1185e-01, -1.8461e-01, 1.9878e-01, -1.3187e-01, 5.0356e-02, -1.0117e-02, 8.2823e-04),
    5: (3.4274, 2.3544e-01, -4.8788e-01, 4.0983e-01, -3.4629e-02, -1.7027e-01, 1.0308e-01, -1.8752e-02),
    6: (1.2797, 1.0866e-01, -2.8762e-01, 1.2848e-01, 2.1795e-01, -2.9585e-01, 1.3476e-01, -2.1849e-02),
    7: (5.0535, -5.2529e-02, 1.0339e-01, -2.5957e-01, 3.6489e-01, -2.7572e-01, 1.0898e-01, -1.7686e-02),
    8: (26.949, 3.9894e-03, -2.8544e-02, 2.4999e-02, -1.0139e-02, -2.7687e-03, 4.4349e-03, -1.0912e-03),
    9: (-99.0, 1.96e-01, -4.2936e-01, 5.6055e-01, -3.9955e-01, 1.4493e-01, -2.23e-02, 5.8897e-04),
    10: (-10.408, 3.7393e-02, -1.4159e-01, 1.8405e-01, -9.1397e-02, 1.6231e-03, 1.1822e-02, -2.5916e-03),
    11: (12.689, -2.2869e-02, 2.0879e-03, -1.5495e-02, 2.9991e-02, -2.2304e-02, 7.4559e-03, -9.3914e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
