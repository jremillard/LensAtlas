"""US10520704B2/embodiment-3: camera lens, 6 elements, 6.2 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.2 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.0, 2.115, (1.569, 56)),  # 1
    (4.764, 1.967, None),
    (-2.936, 1.014, (1.639, 23.5)),
    (-11.095, 0.1, None),
    (14.623, 2.217, (1.954, 32.3)),  # 5
    (-11.643, 0.109, None),
    (0.0, 2.861, None),  # 7: stop
    (6.427, 2.56, (1.534, 55.9)),
    (-7.946, 0.043, None),
    (0.0, 0.057, None),  # 10
    (23.968, 2.522, (1.534, 55.9)),
    (-3.115, 0.202, None),
    (-2.007, 1.12, (1.639, 23.5)),
    (-7.808, 2.0, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.121, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.7121, -8.7736e-04, 3.9279e-05, 0.0, 0.0),
    4: (-42.039, 3.6919e-03, -4.3343e-05, 0.0, 0.0),
    8: (-2.0098, -5.9049e-04, -2.0503e-05, 7.1409e-06, 0.0),
    9: (-10.129, -3.6077e-03, 4.0664e-04, -6.5785e-06, 0.0),
    11: (21.224, -1.1378e-03, 6.1745e-05, 2.6049e-05, -2.2182e-06),
    12: (-7.4612, -9.267e-03, 1.1743e-03, -6.6886e-05, 1.4302e-06),
    13: (-4.01, 4.4096e-04, 1.1591e-04, -4.8621e-06, 6.9113e-07),
    14: (-44.503, 1.2431e-02, -1.0437e-03, 5.3537e-05, -2.7836e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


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
