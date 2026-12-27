"""US9429737B2/embodiment-9: miniature camera lens, 6 elements, 3.61 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.61 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.233, 0.331, (1.566, 61.1)),  # 1
    (50.58, 0.0, None),
    (0.0, 0.04, None),  # 3: stop
    (4.736, 0.376, (1.544, 55.9)),
    (-917.431, 0.25, None),  # 5
    (-8.929, 0.36, (1.535, 56.3)),
    (-3.185, 0.25, None),
    (-0.885, 0.31, (1.64, 23.3)),
    (-2.543, 0.03, None),
    (1.306, 0.35, (1.535, 56.3)),  # 10
    (3.996, 0.402, None),
    (2.086, 0.91, (1.535, 56.3)),
    (1.567, 0.492, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.6696, -4.2583e-02, 2.4025e-02, -4.7855e-02, 3.9453e-02, 1.2321e-02, 0.0, 0.0),
    2: (3.0, -2.5116e-01, 7.1515e-01, -1.3143e+00, 1.3484e+00, -5.3101e-01, 0.0, 0.0),
    4: (-2.7243, -2.8616e-01, 7.1316e-01, -1.5094e+00, 1.47e+00, -7.278e-01, 0.0, 0.0),
    5: (-1136700.0, -2.1773e-01, -6.7199e-02, 1.8394e-02, -2.5422e-01, 4.3056e-01, -2.3397e-01, 0.0),
    6: (-20.0, -1.559e-01, -1.0564e-01, 3.5621e-04, 2.7096e-01, -2.2734e-01, 1.2124e-01, 0.0),
    7: (-2.896, -1.3402e-01, -1.1398e-01, 3.3246e-02, 1.6329e-01, -1.7814e-01, 1.043e-01, 0.0),
    8: (-3.8775, -3.5156e-01, 5.1129e-02, 5.6625e-01, -6.5299e-01, 4.569e-01, -1.5103e-01, 0.0),
    9: (2.5785, -3.0132e-01, 3.0096e-01, 1.0006e-02, -9.5128e-02, 9.074e-02, -2.7069e-02, 0.0),
    10: (-9.0832, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-11.867, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-3.0883, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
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
