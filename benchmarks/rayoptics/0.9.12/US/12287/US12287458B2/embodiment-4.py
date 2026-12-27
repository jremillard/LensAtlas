"""US12287458B2/embodiment-4: camera lens, 5 elements, 30.96 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.96 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.311, 3.6, (1.545, 56.1)),  # 1
    (40.054, 0.575, None),
    (-79.203, 1.444, (1.71, 16)),
    (15.353, 0.312, None),
    (0.0, 0.228, None),  # 5: stop
    (-46.843, 1.8, (1.669, 19.5)),
    (-9.073, 0.521, None),
    (6.494, 0.835, (1.66, 20.4)),
    (4.77, 0.76, None),
    (4.346, 0.75, (1.534, 56)),  # 10
    (4.063, 10.0, None),
    (0.0, 0.56, (1.517, 64.2)),
    (0.0, 9.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.33861, -7.9368e-06, -7.0006e-06, 1.6782e-07, -1.1316e-08, 1.7259e-10, -1.7832e-12, 0.0),
    2: (-60.859, -1.442e-04, 1.2596e-06, 6.3724e-08, -5.0164e-08, 1.7738e-09, -1.315e-11, 0.0),
    3: (49.935, -2.0954e-03, 2.338e-04, -1.661e-05, 7.3292e-07, -1.8183e-08, 1.9861e-10, 0.0),
    4: (-9.8434, -3.8754e-03, 5.1687e-04, -4.4024e-05, 2.1907e-06, -5.5738e-08, 5.5958e-10, 0.0),
    6: (-90.0, -4.3044e-05, 2.2341e-04, -2.3856e-05, 1.2404e-06, -2.3119e-08, -1.9285e-10, 8.7409e-12),
    7: (-26.851, 4.5081e-04, 1.6766e-05, -3.3066e-06, 5.1567e-07, -3.5976e-08, 1.3221e-09, -2.0349e-11),
    8: (-4.4892, 9.6803e-04, -1.5263e-04, 1.7157e-05, -1.1181e-06, 3.9403e-08, -6.7098e-10, -6.0494e-13),
    9: (-9.3447, 1.9772e-03, -2.1622e-04, 2.474e-05, -2.1064e-06, 1.0948e-07, -2.9971e-09, 2.3619e-11),
    10: (-5.7962, -8.6029e-04, -2.2009e-04, 2.1666e-05, -1.6721e-06, 9.3365e-08, -2.7777e-09, 2.6534e-11),
    11: (-2.842, -2.3943e-03, 9.0017e-06, -5.7846e-07, 2.1317e-07, -6.6348e-09, -2.2898e-10, 1.0614e-11),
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
