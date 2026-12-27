"""US9268116B2/embodiment-13: miniature camera lens, 6 elements, 3.65 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.65 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.24, None),  # 1: stop
    (1.439, 0.509, (1.544, 55.9)),
    (-184.176, 0.07, None),
    (-5.787, 0.25, (1.64, 23.3)),
    (9.232, 0.265, None),  # 5
    (6.15, 0.25, (1.64, 23.3)),
    (4.895, 0.175, None),
    (-4.806, 0.413, (1.544, 55.9)),
    (-4.643, 0.05, None),
    (-5.27, 0.55, (1.544, 55.9)),  # 10
    (-1.219, 0.48, None),
    (-7.143, 0.395, (1.535, 55.7)),
    (1.441, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.352, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.3743, 1.4173e-01, -7.3483e-02, 2.2287e-01, -6.7861e-01, 9.2136e-01, -5.3258e-01),
    3: (-1.0, -5.5698e-02, 1.2438e-01, -8.4381e-02, -3.7733e-01, 6.4476e-01, -3.12e-01),
    4: (-20.0, -1.3589e-02, 1.7346e-01, 2.086e-01, -1.3172e+00, 1.8736e+00, -7.855e-01),
    5: (-1.0, -3.5788e-02, 1.8486e-01, -1.5601e-01, -8.6518e-02, 1.8624e-01, -5.1121e-02),
    6: (3.0, -4.0078e-01, 7.8091e-02, -3.6671e-01, 6.9039e-01, -3.7566e-01, -4.0814e-03),
    7: (2.2943, -2.524e-01, -2.2886e-02, 8.1978e-02, 8.4299e-02, -1.7319e-02, 4.0598e-03),
    8: (2.4595, -1.126e-02, 1.8525e-02, 8.927e-03, -3.2943e-03, 3.1531e-03, -5.3819e-04),
    9: (-13.632, -2.3674e-02, -2.8692e-02, -7.0414e-03, 2.8289e-03, 3.6722e-03, 2.4826e-04),
    10: (0.0, 1.1043e-01, -1.1658e-02, -1.3161e-01, 1.342e-01, -6.3921e-02, 1.2116e-02),
    11: (-5.063, -3.4976e-02, 1.6194e-01, -1.1089e-01, 3.2485e-02, -4.5783e-03, 2.2262e-04),
    12: (2.5017, -5.4414e-02, -2.2776e-02, 2.5637e-02, -7.4561e-03, 9.3837e-04, -5.117e-05),
    13: (-7.4884, -7.3307e-02, 2.4826e-02, -7.2027e-03, 1.3626e-03, -1.6517e-04, 9.5239e-06),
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
