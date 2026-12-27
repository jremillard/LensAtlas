"""US9864171B2/embodiment-8: miniature camera lens, 5 elements, 5.04 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.04 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.377, None),  # 1: stop
    (1.229, 0.574, (1.544, 55.9)),
    (33.442, 0.098, None),
    (4.061, 0.25, (1.639, 23.5)),
    (1.356, 0.319, None),  # 5
    (4.347, 0.25, (1.639, 23.5)),
    (4.763, 1.21, None),
    (-8.648, 0.3, (1.544, 55.9)),
    (4.435, 0.123, None),
    (11.338, 0.575, (1.639, 23.5)),  # 10
    (-54.039, 0.244, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.043351, 9.3752e-03, -1.111e-02, 1.2668e-02, -4.8302e-03, 0.0, 0.0, 0.0),
    3: (-1.0, 2.8757e-02, -1.284e-02, 8.4014e-02, -7.1525e-02, 0.0, 0.0, 0.0),
    4: (-1.0, -1.9691e-01, 3.4551e-01, -8.1231e-02, -1.0206e-01, 0.0, 0.0, 0.0),
    5: (1.1847, -3.4324e-01, 5.8295e-01, -3.2692e-01, 3.8781e-01, 0.0, 0.0, 0.0),
    6: (9.0055, -5.8596e-02, 1.4156e-01, 2.2314e-01, -2.1913e-01, 0.0, 0.0, 0.0),
    7: (-1.0, 9.0187e-02, 2.5772e-02, 4.5101e-01, -5.2796e-01, 1.3228e-01, 0.0, 0.0),
    8: (-1.0, -5.3935e-02, -1.3216e-01, 1.9727e-01, -1.3633e-01, 5.7659e-02, -1.3499e-02, 1.3083e-03),
    9: (-1.0, 8.2366e-03, -9.9224e-02, 5.2752e-02, -1.8475e-02, 8.215e-03, -2.8456e-03, 3.7615e-04),
    10: (-26.605, -3.2572e-02, 1.0214e-01, -1.9597e-01, 1.4279e-01, -5.1307e-02, 9.1047e-03, -6.3354e-04),
    11: (-72.579, -9.3396e-02, 9.1349e-02, -9.5207e-02, 5.3534e-02, -1.6498e-02, 2.6502e-03, -1.7113e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
