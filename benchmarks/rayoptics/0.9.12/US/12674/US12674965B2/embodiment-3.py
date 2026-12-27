"""US12674965B2/embodiment-3: miniature camera lens, 7 elements, 1.6 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.6 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.36, 1.2, (1.61, 60.63)),  # 1
    (3.59, 2.12, None),
    (-42.97, 0.6, (1.62, 60.32)),
    (2.0, 1.35, None),
    (-70.08, 1.77, (1.76, 27.57)),  # 5
    (-4.82, 1.23, None),
    (0.0, 0.12, None),  # 7: stop
    (5.98, 1.0, (1.53, 66.49)),
    (-3.71, 0.05, None),
    (731.2, 1.04, (1.62, 60.32)),  # 10
    (-2.47, 0.05, None),
    (-13.89, 0.72, (1.76, 27.58)),
    (1.89, 0.24, None),
    (6.68, 1.86, (1.55, 64.88)),
    (-2.59, 0.3, None),  # 15
    (0.0, 0.4, (1.52, 64.17)),
    (0.0, 1.29, None),
    (0.0, 0.5, (1.52, 64.17)),
    (0.0, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-79.5268066, 8.92641e-03, -8.8454e-04, 3.93255e-05, -2.60883e-07, 0.0, 0.0),
    4: (-3.01613013, 5.4415827e-02, -2.61442e-03, 1.956074e-03, -1.19888e-05, 0.0, 0.0),
    5: (59.3943289, -1.6225401e-02, 1.156351e-03, -9.37834e-04, -5.53173e-05, 0.0, 0.0),
    6: (1.43961656, -6.230186e-03, -1.64085e-04, -1.09085e-04, 3.96875e-05, 0.0, 0.0),
    10: (90.0, 4.01344e-04, -4.22131e-03, 5.95684e-04, -3.30523e-04, 0.0, 0.0),
    11: (-0.555243651, 3.5328748e-02, -1.7168152e-02, 1.0320882e-02, -7.264331e-03, 2.2552e-03, -2.4661e-04),
    12: (46.7693001, -7.3497764e-02, 1.8808311e-02, 6.416221e-03, -9.596024e-03, 3.3998e-03, -3.8882e-04),
    13: (-3.11249773, -6.0094842e-02, 3.260842e-02, -1.1442781e-02, 2.453874e-03, -2.8878e-04, 1.3965e-05),
    14: (-17.6383041, 3.2006766e-02, -1.3081178e-02, 3.844563e-03, -7.2872e-04, 8.2452e-05, -4.155e-06),
    15: (-0.708570917, 1.0228864e-02, -1.865801e-03, 1.465608e-03, -4.46493e-04, 7.1652e-05, -4.3994e-06),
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
