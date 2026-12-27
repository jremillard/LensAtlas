"""US10379322B2/embodiment-9: miniature camera lens, 5 elements, 9.62 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.62 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.778, 0.924, (1.511, 56.8)),  # 1
    (9.985, 0.146, None),
    (0.0, 0.181, None),  # 3: stop
    (-6.659, 0.25, (1.639, 23.5)),
    (3.992, 0.331, None),  # 5
    (3.427, 0.558, (1.671, 19.3)),
    (71.129, 0.04, None),
    (12.34, 0.622, (1.534, 55.9)),
    (-3.325, 0.04, None),
    (5.287, 0.617, (1.584, 28.2)),  # 10
    (1.651, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.15, None),
    (0.0, 5.3, (1.517, 64.2)),
    (0.0, 1.755, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.41992, 1.7883e-03, 3.2275e-03, -3.3798e-03, 1.129e-03, -1.9031e-04, 0.0, 0.0),
    2: (-66.96, 1.0375e-02, -1.916e-03, 1.8725e-03, -1.5558e-03, 2.2352e-04, 0.0, 0.0),
    4: (-97.941, -1.14e-01, 1.4065e-01, -8.2207e-02, 2.6645e-02, -4.6426e-03, 3.4401e-04, 0.0),
    5: (-8.7356, -1.2661e-01, 1.2766e-01, -5.4006e-02, 6.0192e-03, 2.9893e-03, -1.0962e-03, 1.1207e-04),
    6: (-3.0917, -4.8295e-02, -2.6813e-03, 2.4675e-02, -1.5641e-02, 4.2779e-03, -5.3367e-04, 2.4595e-05),
    7: (-91.489, 3.2171e-02, -1.1842e-01, 1.2579e-01, -6.8557e-02, 2.0586e-02, -3.2883e-03, 2.2128e-04),
    8: (25.456, 7.0691e-02, -1.52e-01, 1.407e-01, -6.7388e-02, 1.7244e-02, -2.3265e-03, 1.3609e-04),
    9: (-31.278, 7.8012e-03, -7.669e-02, 1.0357e-01, -6.3069e-02, 1.984e-02, -3.2056e-03, 2.1505e-04),
    10: (-86.88, 3.9136e-02, -1.7225e-01, 2.2453e-01, -1.5597e-01, 5.9252e-02, -1.1654e-02, 9.331e-04),
    11: (-9.2972, 8.5367e-02, -1.437e-01, 1.5155e-01, -1.0356e-01, 4.2273e-02, -9.2539e-03, 8.3277e-04),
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
