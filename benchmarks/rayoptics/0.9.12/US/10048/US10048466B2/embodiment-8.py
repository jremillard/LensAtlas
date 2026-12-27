"""US10048466B2/embodiment-8: wide-angle lens, 6 elements, 2.26 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.26 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.963, 0.6, (1.729, 54.5)),  # 1
    (3.741, 10.203, None),
    (-25.971, 2.373, (1.634, 23.8)),
    (77.228, 0.1, None),
    (5.753, 4.0, (1.847, 23.8)),  # 5
    (4.006, 0.55, None),
    (4.36, 2.231, (1.754, 52.3)),
    (363.636, 0.03, None),
    (0.0, 0.07, None),  # 9: stop
    (4.953, 3.564, (1.62, 60.3)),  # 10
    (-4.047, 0.08, None),
    (-5.503, 0.76, (1.66, 20.4)),
    (11.224, 1.7, None),
    (0.0, 0.85, (1.517, 64.2)),
    (0.0, 0.906, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-11.383, -6.7079e-05, 3.4287e-07, 0.0),
    2: (-0.52071, 4.231e-05, 2.3264e-06, 0.0),
    3: (-16.15, 4.8297e-04, 3.4685e-05, -1.0111e-06),
    4: (-20.0, 9.9625e-04, 4.426e-05, -8.9563e-07),
    7: (-0.34884, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, 0.0, 0.0),
    12: (4.6965, -9.825e-03, 1.1297e-03, 7.848e-05),
    13: (-10.246, -4.8662e-03, 1.3558e-03, -3.8728e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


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
