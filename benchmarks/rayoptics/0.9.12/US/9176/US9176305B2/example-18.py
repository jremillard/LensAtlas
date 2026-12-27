"""US9176305B2/example-18: camera lens, 6 elements, 4.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.7886, 1.75, (1.755, 52.3)),  # 1
    (3.5538, 1.5, None),
    (9.0635, 2.5, (1.83481, 42.7)),
    (-13.5645, 0.95, None),
    (77.8236, 0.8, (1.63355, 23.6)),  # 5
    (4.656, 0.25, None),
    (0.0, 0.25, None),  # 7: stop
    (-124.6886, 2.9, (1.58313, 59.4)),
    (-4.6122, 0.15, None),
    (4.2172, 3.0, (1.53389, 56)),  # 10
    (-5.6427, 1.0, None),
    (-4.7018, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.0771, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, 2.5869581e-02, -8.3884335e-02, 8.9865171e-02, -5.8785515e-02, 2.0355547e-02, -2.8255948e-03),
    6: (-1.0, 1.2510596e-03, -1.9658086e-02, 5.0704022e-03, 2.2390423e-03, -1.7745286e-03, 4.1570054e-04),
    10: (-1.0, -1.2384623e-03, 2.5659755e-03, -1.3416888e-03, 6.9608287e-04, -1.6535504e-04, 2.0081774e-05),
    11: (-1.0, 9.4807217e-03, -8.4663952e-03, 5.0457963e-03, -1.6745566e-03, 3.4808366e-04, -3.0696592e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
