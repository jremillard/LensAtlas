"""US12436368B2/table-7: miniature camera lens, 7 elements, 1.908 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.908 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.849, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.229, None),
    (-9.832, 0.8, (1.539, 56)),
    (3.7, 0.926, None),
    (-29.217, 1.119, (1.842, 22.3)),  # 5
    (-6.783, 0.844, None),
    (0.0, 0.319, None),  # 7: stop
    (-9.046, 1.871, (1.539, 56)),
    (-3.014, 0.11, None),
    (4.512, 2.07, (1.537, 56.1)),  # 10
    (-4.051, 0.18, None),
    (-4.233, 0.8, (1.668, 20.4)),
    (5.278, 0.196, None),
    (4.889, 2.238, (1.539, 56)),
    (-5.312, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.705e-02, -2.312e-03, 1.491e-04, -3.304e-06),
    4: (0.0, 2.674e-02, 1.746e-04, 9.932e-04, -3.207e-04),
    5: (0.0, 4.283e-03, 2.746e-03, -5.856e-04, -8.119e-05),
    6: (0.0, 1.137e-02, 1.758e-03, -8.455e-04, 5.616e-05),
    8: (0.0, 1.466e-02, -3.524e-03, 1.693e-04, -1.27e-04),
    9: (0.0, 1.783e-04, 4.792e-04, -2.134e-04, 0.0),
    10: (0.0, -6.647e-03, 8.865e-04, -7.772e-05, 1.018e-05),
    11: (0.0, -1.542e-02, 9.416e-03, -1.845e-03, 1.155e-04),
    12: (0.0, -9.448e-03, 6.847e-03, -1.62e-03, 7.629e-05),
    13: (0.0, 3.678e-03, -1.342e-03, 5.264e-05, -5.933e-07),
    14: (-0.566, -2.428e-03, 4.665e-04, -6.586e-05, 1.414e-06),
    15: (-12.5, -7.634e-03, 1.633e-03, -1.443e-04, 3.388e-06),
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
