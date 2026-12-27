"""US9170400B2/embodiment-1: miniature camera lens, 6 elements, 3.47 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.47 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.055, 0.436, (1.535, 56.3)),  # 1
    (5.815, 0.064, None),
    (0.0, 0.397, None),  # 3: stop
    (3.238, 0.24, (1.65, 21.4)),
    (1.977, 0.198, None),  # 5
    (2.659, 0.475, (1.53, 55.8)),
    (4.901, 0.256, None),
    (-3.584, 0.475, (1.53, 55.8)),
    (-1.521, 0.035, None),
    (-3.811, 0.664, (1.53, 55.8)),  # 10
    (-0.715, 0.085, None),
    (7.371, 0.274, (1.535, 55.7)),
    (0.578, 0.8, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.36, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.0194, -3.7725e-02, -3.2839e-03, -3.7996e-02, -3.4633e-03, 2.4365e-02, -2.904e-02),
    2: (-1.0, -3.135e-02, -3.0835e-02, 3.3825e-02, -4.2154e-02, -3.2997e-02, 3.4261e-02),
    4: (-18.101, -1.2624e-01, -1.1921e-02, -4.2324e-02, 3.514e-02, -4.3704e-02, 2.4948e-02),
    5: (-9.6709, -5.3398e-02, -2.1497e-02, 5.5818e-03, -1.3634e-02, 1.0261e-02, -1.2555e-03),
    6: (-13.79, 9.2669e-03, -7.0849e-03, 1.2561e-02, -1.3439e-02, 3.1719e-03, -1.6891e-04),
    7: (-20.0, -1.9461e-02, -1.6379e-02, 8.3751e-03, -3.5147e-03, -3.1053e-04, 0.0),
    8: (4.2021, 2.2335e-02, 7.5734e-03, -1.6317e-02, 1.5897e-02, -4.2519e-03, 3.3195e-04),
    9: (-1.9404, 1.4684e-02, 3.2847e-03, -2.8133e-04, 2.0961e-04, 3.8732e-04, 0.0),
    10: (-0.2498, 9.646e-03, 3.1046e-03, -2.1596e-03, -1.271e-03, -4.8945e-04, 3.3994e-05),
    11: (-5.667, -7.4826e-02, 3.2747e-02, -9.8268e-03, 3.8125e-03, -4.6438e-04, -9.8855e-05),
    12: (-1.0, -8.9919e-02, 7.9325e-03, 4.7429e-03, -8.4528e-04, -9.9916e-05, 2.03e-05),
    13: (-4.826, -5.3155e-02, 1.2765e-02, -2.1281e-03, 1.6626e-04, -6.4657e-06, 2.3319e-07),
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
