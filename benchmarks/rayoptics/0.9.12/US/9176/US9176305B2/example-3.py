"""US9176305B2/example-3: camera lens, 6 elements, 4.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.0129, 1.75, (1.58913, 61.1)),  # 1
    (3.2427, 1.5, None),
    (13.4957, 2.5, (1.883, 40.8)),
    (-10.1818, 0.3534, None),
    (0.0, 0.7, None),  # 5: stop
    (-15.9152, 0.8, (1.61396, 25.5)),
    (4.2073, 0.5, None),
    (0.0, 2.9, (1.755, 52.3)),
    (-5.3446, 0.15, None),
    (4.4186, 2.85, (1.53389, 56)),  # 10
    (-5.3999, 1.0, None),
    (-5.755, 0.8, (1.92286, 18.9)),
    (-69.4406, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.3017, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.6677331e-02, -9.7197044e-02, 9.5848527e-02, -5.8923384e-02, 2.1062742e-02, -3.2709489e-03),
    7: (-1.0, 8.0900739e-04, -3.4328187e-02, 1.0433354e-02, 4.8917749e-03, -3.2515191e-03, 5.2449069e-04),
    10: (-1.0, 5.3048187e-04, 4.2020115e-04, -1.0424387e-03, 6.7423158e-04, -1.6889531e-04, 1.8982183e-05),
    11: (-1.0, 9.9294267e-03, -9.1212758e-03, 5.1569905e-03, -1.5994216e-03, 2.9187101e-04, -2.1526746e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
