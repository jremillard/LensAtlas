"""US12461342B2/table-1: miniature camera lens, 7 elements, 1.875 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.875 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.832, 0.8, (1.776, 49.6)),  # 1
    (4.0, 1.729, None),
    (-38.524, 0.8, (1.623, 60.3)),
    (4.426, 1.918, None),
    (-4.155, 1.689, (1.626, 25.9)),  # 5
    (-3.009, 0.53, None),
    (-4.727, 1.493, (1.511, 68.1)),
    (-2.695, 0.11, None),
    (0.0, 0.245, None),  # 9: stop
    (3.642, 1.931, (1.511, 55.1)),  # 10
    (-3.3, 0.192, None),
    (-3.159, 0.8, (1.816, 22.8)),
    (5.134, 0.152, None),
    (3.903, 2.163, (1.623, 60.3)),
    (-6.318, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.5267e-02, -6.8019e-04, -2.2476e-05, 1.3313e-06),
    4: (0.0, 2.3233e-02, 8.3037e-04, 6.4753e-04, -2.0081e-04),
    5: (0.0, -9.8592e-03, 9.6676e-04, 1.7915e-05, 0.0),
    6: (0.0, 1.2897e-02, 1.1779e-03, -2.6412e-04, 1.2287e-04),
    7: (0.0, 9.7541e-03, -3.394e-03, 3.7675e-04, -2.218e-04),
    8: (0.0, -4.0761e-03, 2.3874e-03, -8.9545e-04, 8.6378e-05),
    10: (0.0, -5.0848e-03, 3.5525e-03, -1.0607e-03, 1.1749e-04),
    11: (0.0, -2.4222e-02, 2.0169e-02, -6.114e-03, 6.8624e-04),
    12: (0.0, -1.6512e-02, 1.4717e-02, -4.5133e-03, 5.1662e-04),
    13: (0.0, 1.1937e-03, -2.139e-03, 8.2537e-04, -8.5193e-05),
    14: (-1.6497, -4.1623e-03, 6.9459e-04, -1.234e-04, 8.9833e-06),
    15: (-10.193, -5.3531e-03, 3.5459e-03, -6.5628e-04, 3.5012e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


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
