"""US9971127B2/embodiment-5: camera lens, 7 elements, 3.208 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.208 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.96518516, 7.241, (1.618, 49.82)),  # 1
    (9.326358432, 3.534, None),
    (11.02214211, 1.521, (1.565, 58)),
    (4.170734261, 5.091, None),
    (-150.4983169, 15.587, (1.904, 31.32)),  # 5
    (-16.45491092, 3.848, None),
    (0.0, -0.931, None),  # 7: stop
    (8.004786547, 1.96, (1.497, 81.61)),
    (-24.10487564, 1.315, None),
    (-16.57233815, 0.302, (2.003, 19.32)),  # 10
    (53.33317594, 0.05, None),
    (8.047429469, 2.213, (1.497, 81.61)),
    (-41.49798653, 2.951, None),
    (7.762139792, 1.894, (1.565, 58)),
    (10.40443208, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-4.06085, 4.751371e-04, -2.025884e-05, 2.307831e-07, -8.732409e-10),
    4: (-0.7471441, 8.049739e-04, -9.449005e-06, -8.340413e-07, 1.642162e-08),
    14: (-5.586348, -3.840736e-04, -5.22858e-05, -9.780278e-06, 3.755641e-07),
    15: (0.8151493, -6.745706e-05, 0.0, -5.640611e-06, 3.911371e-07),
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
