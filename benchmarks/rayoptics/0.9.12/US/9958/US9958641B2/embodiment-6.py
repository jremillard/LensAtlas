"""US9958641B2/embodiment-6: miniature camera lens, 4 elements, 3.367 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.367 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.95863338, 6.02, (1.661, 20.4)),  # 1
    (2.434282258, 0.728, None),
    (0.0, 0.161, None),  # 3: stop
    (-7.728649238, 2.654, (1.565, 58)),
    (-2.914557811, 0.05, None),  # 5
    (4.102591718, 4.13, (1.565, 58)),
    (-2.086869307, 0.05, None),
    (44.45850299, 1.236, (1.661, 20.4)),
    (2.380045645, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),  # 10
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.502009, 1.121387e-03, 1.514408e-05, -7.089904e-07, 2.290982e-08),
    2: (-2.427431, 3.90567e-02, 2.621951e-02, -2.017899e-02, 9.249652e-03),
    4: (-50.0, -1.517579e-02, 5.586381e-03, -3.97255e-03, 1.362984e-03),
    5: (-2.331405, -1.713765e-02, -7.094846e-04, 2.227212e-04, -5.663162e-05),
    6: (-3.1767, 1.067811e-03, 3.142067e-04, -4.901202e-05, 1.915013e-06),
    7: (-5.478225, -3.357851e-03, 5.657456e-04, -6.632229e-05, 2.970023e-06),
    8: (-46.04642, -1.012794e-02, -8.637325e-04, 2.215609e-04, -8.559786e-06),
    9: (-10.14863, -1.870754e-02, 2.178348e-03, -1.297466e-04, 4.809582e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
