"""US11467376B2/embodiment-8: telephoto lens, 3 elements, 30.12 mm, f/3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 30.12 / 3.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.171, None),  # 1: stop
    (7.163, 1.683, (1.804, 46.6)),
    (23.358, 0.021, None),
    (12.137, 1.371, (1.847, 23.8)),
    (6.152, 1.33, None),  # 5
    (-11.455, 0.844, (1.566, 37.4)),
    (-12.227, -0.127, None),
    (0.0, 5.127, None),
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 8.815, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, -2.7083e-04, 4.0677e-05, 1.9472e-05, -4.5093e-06, 5.9027e-07, -4.1159e-08, 1.166e-09),
    7: (0.0, 2.3203e-04, 2.0983e-05, 2.8254e-05, -6.4932e-06, 8.5366e-07, -5.9049e-08, 1.6634e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
