"""US8599498B2/table-16: miniature camera lens, 5 elements, 5.46 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.46 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.1697, 1.064, (1.535, 56.3)),  # 1
    (12.304605, 0.071, None),
    (1.696, 0.326, (1.633, 23.4)),
    (0.963304, 0.894, None),
    (0.0, 0.07, None),  # 5: stop
    (8.750431, 0.663, (1.535, 56.3)),
    (-2.244844, 0.375, None),
    (3.603967, 0.454, (1.633, 23.4)),
    (2.833225, 0.894, None),
    (-2.294771, 1.09, (1.535, 56.3)),  # 10
    (-8.561664, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.234, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.554366, -4.88427e-03, -6.90477e-03, 5.60333e-04, 8.57935e-05, 9.77121e-07, 0.0, 0.0),
    2: (-79.7906, -2.37959e-03, 8.90932e-03, -6.76861e-03, 2.06658e-03, -2.04404e-04, 0.0, 0.0),
    3: (0.125679, -6.35619e-02, 9.01462e-02, -4.34394e-02, 7.24748e-03, -3.45841e-03, 0.0, 0.0),
    4: (-0.0612449, -1.08937e-01, 8.36215e-02, -6.74902e-04, -4.33012e-02, -7.4928e-02, 0.0, 0.0),
    6: (14.1751, -7.03632e-03, -3.32729e-01, 1.12308e+00, -2.17988e+00, 1.45317e+00, 0.0, 0.0),
    7: (-0.00812213, -1.82584e-01, -2.3861e-03, 1.09428e-01, -1.93381e-01, 3.63387e-02, 0.0, 0.0),
    8: (-37.6802, -1.70295e-01, -8.61622e-02, 7.35811e-02, -2.1376e-02, -1.74569e-02, 1.06428e-02, 0.0),
    9: (0.0131168, -1.18887e-01, -3.448e-02, 6.9415e-02, -4.40184e-02, 1.26806e-02, -1.51171e-03, 0.0),
    10: (-4.21061, 6.21409e-02, -2.20903e-02, 7.02838e-03, -1.39556e-03, 9.12454e-05, 1.68041e-05, -3.64435e-06),
    11: (13.4046, -8.48285e-02, 1.0431e-02, -5.58629e-04, 4.44359e-04, 4.16587e-06, -1.15354e-05, 6.29081e-07),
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
