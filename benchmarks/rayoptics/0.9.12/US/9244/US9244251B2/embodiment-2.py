"""US9244251B2/embodiment-2: miniature camera lens, 4 elements, 1.47 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.47 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.227, 0.38, (1.531, 55.8)),  # 1
    (-5.132, 0.38, None),
    (0.0, 0.11, None),  # 3: stop
    (-2.724, 0.44, (1.531, 55.8)),
    (-0.9, 0.08, None),  # 5
    (-1.171, 0.71, (1.531, 55.8)),
    (-0.577, 0.03, None),
    (1.132, 0.3, (1.6375, 23)),
    (0.566, 0.25, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.62, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.66212e-01, -3.96497e-01, 3.39714e-01, -1.28876e-01, -4.22447e-03, 1.29093e-02),
    2: (0.0, 6.19796e-01, -1.55445e+00, 3.19664e+00, -4.05064e+00, 2.73746e+00, -7.42394e-01),
    4: (0.0, -5.07239e-01, -2.31935e+00, 8.16324e+00, 1.90273e+01, -1.45861e+01, -2.68636e+00),
    5: (0.0, 4.39602e-01, 7.11464e-01, -6.36411e+00, 9.19286e+00, 0.0, 0.0),
    6: (0.0, 9.48467e-01, -5.49288e-01, 3.05827e-01, -4.67578e-02, 0.0, 0.0),
    7: (-0.8596, 8.52005e-01, -2.32316e+00, 3.36575e+00, 5.50728e-02, -2.63925e+00, 1.29671e+00),
    8: (0.0, -6.01231e-01, -5.10158e-01, 1.0161e+00, -5.52417e-01, 0.0, 0.0),
    9: (-3.3683, -3.03349e-01, 4.99608e-02, 1.50044e-01, -1.42568e-01, 4.81963e-02, -6.27545e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
