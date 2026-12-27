"""US9122044B2/example-1: zoom lens, 12 elements, 16.49 to 48.56 mm, f/3.6 to 5.59. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d21, d25
    1: (16.49, 3.6, 0.7, 14.58, 2.2, 2.423084),
    2: (27.98, 4.54, 8.67, 7.72, 13.24, 2.417327),
    3: (48.56, 5.59, 22.21, 3.4, 25.01, 2.424048),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 4.0933323e-04, -6.0888867e-04, 1.4419977e-04, -1.4619676e-05, 8.0416169e-08, 6.1299999e-08, 3.1292229e-09, -1.7635605e-10, -4.1002904e-11, -3.4140583e-12, -6.609404e-14, 2.4538915e-14, 3.2551846e-15, 3.5301237e-16, -2.5050314e-17, 3.1545594e-19, -1.0455552e-19, -1.2392007e-20),
    7: (0.0, -1.2811739e-04, -2.6404611e-04, 4.0381724e-05, 5.5734993e-07, -6.1603008e-07, -1.5625782e-09, 6.4187304e-09, 5.3217493e-10, -1.9789871e-11, -9.6388463e-12, -1.0319722e-12, -1.3216914e-14, 1.0643318e-14, 1.7477013e-15, 1.1109141e-16, -1.3183865e-17, -2.3211123e-18, 1.1419089e-19),
    11: (0.0, 8.4079418e-05, -1.5884117e-04, 5.0163675e-05, -8.3478199e-06, -2.0759316e-06, 8.7628996e-07, -1.038198e-07, 3.9240483e-09, -6.6439218e-10, 5.2203771e-11, 3.0635548e-11, 1.2779807e-12, -9.2825959e-13, -1.4403526e-13, -1.4596389e-14, 4.0192223e-15, 1.7353656e-15, -2.0085297e-16),
    12: (0.0, 4.9336044e-05, 1.6565053e-05, -4.7377075e-05, 2.7376819e-05, -6.0241034e-06, 2.5511112e-07, -7.2866935e-09, 2.0274318e-08, -1.7781414e-10, -5.0079019e-10, -7.4718603e-11, 7.0374446e-12, 5.8406459e-12, -8.237423e-13, -2.082741e-14, 2.2352161e-15, 1.2506994e-15, -8.5927388e-17),
    16: (0.0, -2.2718447e-04, 2.5114346e-04, -4.9965869e-05, 1.9673561e-06, 8.9571158e-07, 8.1475858e-08, -8.8732257e-09, -4.0745601e-09, -6.4029472e-10, -3.1160921e-11, 1.2425429e-11, 4.5091154e-12, 7.7613196e-13, 5.122776e-14, -1.5128955e-14, -6.5219152e-15, -9.740058e-16, 2.4600407e-16),
    17: (0.0, 6.8549524e-05, 8.8501534e-05, -6.2564615e-06, 5.6102257e-07, -1.6412544e-07, 7.836793e-09, 8.2051813e-09, 1.6270042e-09, 1.0734148e-10, -3.2465246e-11, -1.3240197e-11, -2.7277581e-12, -2.9460504e-13, 1.8727986e-14, 1.9093148e-14, 4.9610731e-15, 4.8546866e-16, -2.1226761e-16),
}  # fmt: skip


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.2772, 1.37, (1.92286, 18.9)),  # 1
        (34.971, 5.2, (1.83481, 42.73)),
        (170.9704, d3, None),
        (45.0553, 1.0, (1.883, 40.76)),
        (10.3764, 6.2, None),  # 5
        (-74.2538, 1.05, (1.58254, 59.47)),
        (24.3554, 0.1, None),
        (18.4578, 2.5, (1.94595, 17.98)),
        (41.9811, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (21.0609, 3.3, (1.80348, 40.44)),
        (-81.0221, 1.56, None),
        (0.0, 0.71, (1.8, 29.84)),
        (13.114, 4.5, (1.497, 81.54)),
        (-13.114, 2.32, None),  # 15
        (-49.8789, 1.0, (1.58517, 59.41)),
        (38.0025, 5.2, None),
        (48.9365, 3.1, (1.618, 63.33)),
        (-26.6016, 3.6, None),
        (-18.1159, 0.8, (1.54072, 47.23)),  # 20
        (0.0, d21, None),
        (0.0, 2.8, (1.71299, 53.87)),
        (-65.0336, 11.95, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
