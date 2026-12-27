"""US9341820B2/embodiment-6: camera lens, 5 elements, 10.33 mm, f/1.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 10.33 / 1.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.597, 2.677, (1.544, 55.9)),  # 1
    (-24.409, 0.414, None),
    (0.0, 0.703, None),  # 3: stop
    (-3.469, 0.7, (1.639, 23.5)),
    (21.163, 0.4, None),  # 5
    (-32.819, 1.016, (1.639, 23.5)),
    (-4.956, 0.05, None),
    (3.102, 1.207, (1.639, 23.5)),
    (1.953, 0.208, None),
    (2.668, 1.564, (1.544, 55.9)),  # 10
    (8.145, 0.65, None),
    (0.0, 5.5, (1.517, 64.2)),
    (0.0, 0.57, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.16983, 3.492e-05, 3.2729e-05, -9.0979e-06, 6.2626e-07, -3.0411e-08, 0.0, 0.0),
    2: (18.242, 4.7287e-03, -1.6952e-04, -3.7961e-05, 3.0663e-06, -7.2076e-08, 0.0, 0.0),
    4: (-8.1099, 1.0749e-02, -1.4177e-03, -3.9336e-05, 1.9132e-05, -1.3255e-06, 3.0122e-08, 0.0),
    5: (19.319, -5.88e-03, 2.9835e-03, -7.9681e-04, 9.2219e-05, -4.722e-06, 8.7015e-08, 0.0),
    6: (17.897, -2.7463e-02, 8.3192e-03, -1.2348e-03, 1.047e-04, -4.6266e-06, 8.3084e-08, 0.0),
    7: (-8.5776, -9.5772e-03, 3.0089e-03, -4.9321e-04, 6.8686e-05, -6.8182e-06, 3.6689e-07, -7.6112e-09),
    8: (-2.2888, 1.9796e-03, -1.8896e-03, 5.4036e-04, -9.6698e-05, 7.6031e-06, -2.1938e-07, 0.0),
    9: (-3.2392, 2.9846e-02, -1.9276e-02, 6.7816e-03, -1.4732e-03, 1.8905e-04, -1.3081e-05, 3.7339e-07),
    10: (-7.7028, 4.5261e-02, -2.3257e-02, 6.9084e-03, -1.2935e-03, 1.5095e-04, -9.7778e-06, 2.6072e-07),
    11: (-90.0, 1.7303e-02, -8.5626e-03, 2.5589e-03, -5.0238e-04, 6.3036e-05, -4.3358e-06, 1.1807e-07),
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
