"""US11650397B2/table-7: camera lens, 7 elements, 14.189 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 14.189 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.796, 2.549, (1.773, 49.62)),  # 1
    (13.356, 9.898, None),
    (-21.157, 6.31, (1.835, 42.72)),
    (-27.375, 12.715, None),
    (74.491, 4.79, (1.835, 42.72)),  # 5
    (-74.491, 5.794, None),
    (0.0, 4.847, None),  # 7: stop
    (19.719, 6.925, (1.497, 81.56)),
    (-30.988, 3.171, None),
    (-121.884, 2.5, (1.808, 22.76)),  # 10
    (20.397, 1.792, None),
    (25.066, 6.017, (1.593, 68.62)),
    (-67.459, 10.091, None),
    (-86.229, 6.0, (1.77, 49.35)),
    (-120.0, 0.5, None),  # 15
    (0.0, 1.1, (1.517, 64.17)),
    (0.0, 0.5, None),
    (0.0, 1.1, (1.517, 64.17)),
    (0.0, 3.388, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 4.69e-06, 2.63e-08, 0.0, 0.0),
    9: (-3.47, 1.96e-05, -2.34e-08, 0.0, 0.0),
    15: (0.0, -5.35e-05, -3.29e-07, -9.15e-10, -4.88e-12),
    16: (0.0, -3.68e-05, -3.84e-07, 3.62e-10, 1.79e-12),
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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
