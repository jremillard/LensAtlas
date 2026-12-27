"""US11650397B2/table-11: camera lens, 7 elements, 14.11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 14.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.503, 1.5, (1.773, 49.62)),  # 1
    (12.132, 6.891, None),
    (-19.552, 6.214, (1.835, 43.13)),
    (-27.113, 3.304, None),
    (52.797, 3.324, (1.835, 43.13)),  # 5
    (-55.126, 9.687, None),
    (0.0, 2.811, None),  # 7: stop
    (17.961, 5.432, (1.553, 71.68)),
    (-23.868, 1.423, None),
    (-101.211, 1.5, (1.808, 22.76)),  # 10
    (19.934, 6.972, None),
    (20.272, 6.096, (1.619, 63.85)),
    (-34.491, 5.846, None),
    (-22.863, 3.0, (1.81, 40.95)),
    (-120.0, 0.5, None),  # 15
    (0.0, 0.5, (1.517, 64.17)),
    (0.0, 0.5, None),
    (0.0, 0.5, (1.517, 64.17)),
    (0.0, 4.006, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 4.99e-08, 6.95e-09, 0.0, 0.0),
    9: (-3.47, 2.45e-05, -5.69e-08, 0.0, 0.0),
    15: (0.0, -9.06e-05, -2.41e-07, 1.27e-09, 8.58e-12),
    16: (0.0, -4.84e-05, -3.36e-07, 2.69e-09, -4.94e-12),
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
