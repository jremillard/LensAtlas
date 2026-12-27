"""US12436368B2/table-11: miniature camera lens, 7 elements, 1.908 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.908 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.15, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.46, None),
    (-5.844, 0.8, (1.539, 56)),
    (3.7, 0.732, None),
    (11.597, 1.172, (1.669, 20.4)),  # 5
    (-28.998, 0.868, None),
    (0.0, 0.171, None),  # 7: stop
    (-30.86, 1.749, (1.516, 54.1)),
    (-3.0, 0.11, None),
    (4.252, 1.834, (1.537, 56.1)),  # 10
    (-11.322, 0.18, None),
    (-9.779, 0.8, (1.668, 20.4)),
    (3.814, 0.13, None),
    (3.787, 2.304, (1.539, 56)),
    (-4.913, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.991, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.021e-02, -2.859e-03, 2.156e-04, -6.115e-06),
    4: (0.0, 2.226e-02, 3.111e-03, 1.727e-04, -2.586e-04),
    5: (0.0, 4.73e-04, 3.959e-03, -2.932e-04, -2.641e-04),
    6: (0.0, 1.256e-02, 3.401e-03, -9.005e-04, -4.356e-05),
    8: (0.0, 1.14e-02, 6.206e-04, -1.003e-03, 1.386e-04),
    9: (0.0, -3.904e-04, 9.917e-04, -2.298e-04, 0.0),
    10: (0.0, -5.89e-03, 1.229e-03, -2.715e-04, 2.505e-05),
    11: (0.0, -1.914e-02, 1.176e-02, -2.667e-03, 1.958e-04),
    12: (0.0, -1.232e-02, 8.895e-03, -2.3e-03, 1.615e-04),
    13: (0.0, 5.101e-03, -2.769e-03, 2.819e-04, -1.558e-05),
    14: (-0.7631, 1.203e-03, -1.505e-03, 2.413e-04, -1.578e-05),
    15: (-7.579, -3.327e-03, 8.488e-04, -5.874e-05, 3.846e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
