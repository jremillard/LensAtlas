"""US8400717B2/embodiment-1: camera lens, 4 elements, 4.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.7 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.115, None),  # 1: stop
    (2.381, 1.34, (1.62, 60.3)),
    (-4.0963, 0.01, None),
    (-4.0859, 0.35, (1.755, 27.5)),
    (16.5417, 0.682, None),  # 5
    (-1.4902, 0.459, (1.544, 55.9)),
    (-1.75099, 0.371, None),
    (2.02859, 1.073, (1.544, 55.9)),
    (1.71714, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-0.392007, 6.46101e-03, -1.76921e-01, 2.35715e-01, -6.47792e-02, 0.0, 0.0, 0.0),
    7: (0.1864, -1.55466e-01, 1.056e-01, -4.94953e-02, 5.17115e-02, -1.25433e-02, 0.0, 0.0),
    8: (-8.75113, -1.51858e-01, 5.25948e-02, -2.50754e-03, -3.45672e-03, 4.74671e-04, 0.0, -1.22359e-07),
    9: (-4.7908, -8.02035e-02, 2.19041e-02, -3.69414e-03, 2.31689e-04, -3.07399e-06, 3.01992e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
