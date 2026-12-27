"""US10437017B2/embodiment-7: miniature camera lens, 6 elements, 5.02 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.02 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.355, None),  # 1: stop
    (1.449, 0.845, (1.544, 55.9)),
    (-2.707, 0.018, (1.485, 53.2)),
    (-6.479, 0.23, (1.582, 30.2)),
    (2.709, 0.366, None),  # 5
    (-5.798, 0.43, (1.671, 19.5)),
    (-6.91, 0.651, None),
    (2.622, 0.455, (1.511, 56.8)),
    (1.971, 0.515, None),
    (6.463, 0.779, (1.614, 26)),  # 10
    (3.993, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29433, 1.5106e-02, 1.547e-02, -9.4478e-03, 1.3247e-02, -2.7672e-03, 0.0, 0.0),
    3: (-90.534, 9.1438e-02, 1.5817e-01, -2.108e-01, -3.9638e-03, -8.3343e-02, 0.0, 0.0),
    4: (23.166, -3.4179e-02, 3.4681e-01, -4.9982e-01, 4.4478e-01, -2.4355e-01, 0.0, 0.0),
    5: (-9.4915, -2.0307e-02, 3.1663e-01, -9.8006e-01, 2.0539e+00, -2.1975e+00, 1.004e+00, 0.0),
    6: (-58.23, -2.02e-01, 1.5121e-01, -2.6808e-01, 5.461e-01, -4.7818e-01, 1.4918e-01, 0.0),
    7: (20.493, -1.4671e-01, 2.1133e-01, -2.9743e-01, 4.0829e-01, -2.5007e-01, 6.1296e-02, 0.0),
    8: (-0.27739, -2.5816e-01, 1.1067e-01, -9.0959e-02, 6.6713e-02, -2.6111e-02, 4.8436e-03, -2.8553e-04),
    9: (-10.645, -1.1141e-01, 1.0977e-02, 5.7477e-03, -4.7957e-03, 2.2129e-03, -5.7293e-04, 5.4657e-05),
    10: (-97.068, -1.1125e-01, 4.7821e-02, -1.4081e-02, 2.5236e-03, -1.8077e-04, -8.2273e-06, 1.5905e-06),
    11: (-39.642, -6.7669e-02, 1.459e-02, 3.2254e-03, -2.832e-03, 7.0284e-04, -8.0431e-05, 3.6731e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 3: 4, 4: 6, 5: 8, 6: 10}  # number: front surface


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
