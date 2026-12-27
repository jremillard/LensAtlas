"""US9310587B2/embodiment-8: miniature camera lens, 5 elements, 4.36 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.36 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.088, None),  # 1: stop
    (-76.171, 0.91, (1.548, 45.7)),
    (-1.454, 0.106, None),
    (-9.135, 0.256, (1.639, 23.5)),
    (4.868, 0.435, None),  # 5
    (-6.694, 0.566, (1.535, 56.3)),
    (-8.409, 0.485, None),
    (-0.772, 0.33, (1.583, 30.2)),
    (-1.017, 0.05, None),
    (1.23, 0.8, (1.544, 55.9)),  # 10
    (1.532, 1.2, None),
    (0.0, 0.39, (1.517, 64.2)),
    (0.0, 1.094, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -8.434e-02, -1.2416e-02, -1.4523e-02, -3.1299e-02, -1.3918e-03, -2.409e-03, -3.516e-03),
    3: (-5.7707, -1.3484e-01, -3.9245e-03, 2.8068e-02, -2.5902e-02, -1.7151e-02, 2.8596e-02, -1.13e-02),
    4: (19.426, 1.0049e-01, -1.7832e-01, 1.6035e-01, -1.1823e-01, 6.1569e-02, -1.6853e-02, 1.6218e-03),
    5: (-13.032, 3.6964e-02, -3.5234e-02, -2.3998e-03, -1.1517e-03, 6.3657e-03, -3.2647e-03, 5.2449e-04),
    6: (-9.9341, -3.3952e-02, 4.2699e-02, -4.0126e-02, 3.6e-02, -2.2464e-02, 7.0217e-03, -8.0346e-04),
    7: (17.678, -5.0537e-02, 3.8403e-02, -2.6393e-02, 8.9427e-03, -1.2126e-03, -2.317e-04, 8.7517e-05),
    8: (-2.1552, 1.5993e-01, -1.2584e-01, 8.3263e-02, -4.0406e-02, 1.2522e-02, -2.2101e-03, 1.656e-04),
    9: (-1.4941, 1.054e-01, -4.8738e-02, 2.363e-02, -6.5393e-03, 1.04e-03, -7.892e-05, -4.8867e-07),
    10: (-3.1281, -1.5762e-02, 4.0741e-03, -3.1517e-03, 1.1537e-03, -2.3771e-04, 2.6185e-05, -1.1858e-06),
    11: (-2.762, -1.0079e-02, -1.8375e-03, 7.4769e-04, -1.4321e-04, 1.4726e-05, -7.2422e-07, 1.0495e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
