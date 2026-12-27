"""US9835829B2/embodiment-5: miniature camera lens, 5 elements, 1.174 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.174 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.22805, 7.97905, (1.565, 58)),  # 1
    (6.30816, 21.79378, None),
    (-100.262, 1.208962, (1.565, 58)),
    (10.4778, 12.54886, None),
    (0.0, 0.26643, None),  # 5: stop
    (4.29722, 0.829451, (1.514, 56.8)),
    (10.76718, 1.440879, None),
    (3.52308, 3.112357, (1.565, 58)),
    (-1.50105, 0.097704, None),
    (-1.21547, 1.599487, (1.65, 21.4)),  # 10
    (-5.32344, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.432575, 1.38216e-05, -1.6522e-06, -3.95917e-09, 2.09628e-10, -2.86973e-13, -3.08344e-15),
    2: (-0.794138, 7.79532e-05, -1.87356e-07, 9.86538e-11, -4.14409e-11, 1.42065e-12, -6.591e-15),
    3: (-50.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (3.124682, 3.03009e-04, -2.83718e-05, 2.28052e-06, -3.9877e-08, -3.17951e-12, 1.25435e-14),
    6: (-7.66839, 6.50228e-03, -8.72992e-04, 1.33073e-04, -1.00686e-05, 2.30144e-19, 8.76433e-20),
    7: (-49.992715, -5.32697e-03, 2.65009e-04, 9.64475e-05, -1.19181e-05, -2.13985e-19, 4.21422e-19),
    8: (-3.526101, 1.68416e-03, -4.82435e-04, 2.14704e-05, -3.39621e-06, 1.07881e-18, -3.94386e-20),
    9: (-3.796562, -7.46776e-04, -1.44832e-04, -1.5501e-05, 1.16646e-06, -5.92227e-18, -4.16111e-19),
    10: (-3.268786, 7.25558e-03, -5.88601e-04, -2.78615e-05, 6.32027e-06, -2.57488e-18, 5.11577e-19),
    11: (-50.0, 1.73448e-02, -2.19366e-04, -1.32293e-04, 1.31507e-05, -3.81495e-18, 1.03587e-18),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
