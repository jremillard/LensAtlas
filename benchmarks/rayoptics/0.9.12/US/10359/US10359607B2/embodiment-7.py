"""US10359607B2/embodiment-7: camera lens, 5 elements, 4.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.7 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.045, 0.423, (1.545, 56.1)),  # 1
    (3.962, 1.063, None),
    (0.0, 0.069, None),  # 3: stop
    (9.317, 2.043, (1.729, 54.7)),
    (-3.099, 0.04, None),  # 5
    (10.062, 0.573, (1.639, 23.3)),
    (2.924, 0.554, None),
    (-40.675, 1.81, (1.804, 46.5)),
    (-4.346, 0.838, None),
    (5.098, 0.931, (1.639, 23.3)),  # 10
    (1.937, 0.7, None),
    (0.0, 0.27, (1.517, 64.2)),
    (0.0, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (5.7866, 3.3665e-02, 5.0629e-03, -3.8695e-03, 1.4875e-03, -1.392e-04, 0.0, 0.0),
    2: (6.3864, 4.1485e-02, 2.2799e-02, -2.1916e-02, 1.1589e-02, -1.5205e-03, 0.0, 0.0),
    6: (20.65, -3.8669e-02, 2.5928e-02, -1.9201e-02, 9.4567e-03, -2.4788e-03, 2.6182e-04, 0.0),
    7: (0.080748, -4.6308e-02, 2.6319e-02, -1.3971e-02, 5.0911e-03, -1.0109e-03, 8.3455e-05, 0.0),
    10: (-5.8066, -6.8113e-02, 1.723e-02, -5.2225e-03, 1.2826e-03, -2.2048e-04, 2.2285e-05, -9.2896e-07),
    11: (-5.4977, -2.8941e-02, 6.3891e-03, -1.1188e-03, 1.3257e-04, -1.0313e-05, 4.6884e-07, -9.0329e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
