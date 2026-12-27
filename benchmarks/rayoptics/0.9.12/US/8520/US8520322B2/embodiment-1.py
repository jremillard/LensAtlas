"""US8520322B2/embodiment-1: camera lens, 5 elements, 17.15 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 17.15 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.1436, 2.6, (1.583, 30.2)),  # 1
    (5.3332, 1.102, None),
    (37.3795, 0.787, (1.514, 56.8)),
    (-99.9985, 0.378, None),
    (0.0, 0.199, None),  # 5: stop
    (35.903, 3.073, (1.772, 49.6)),
    (-4.496, 0.01, None),
    (-4.496, 2.272, (1.847, 23.8)),
    (-7.503, 3.164, None),
    (-4.946, 0.9, (1.487, 70.4)),  # 10
    (-38.642, 4.0, None),
    (0.0, 0.7, (1.516, 64.1)),
    (0.0, 3.619, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0867676, 3.14455e-05, 5.02475e-06, -1.26917e-07, 0.0),
    2: (1.59858, 2.00518e-04, 9.33922e-05, -9.98597e-06, 2.07407e-06),
    3: (-26.849, -2.64671e-03, -1.43816e-04, 1.46857e-06, -2.94437e-06),
    4: (-11.1994, -3.85852e-03, -1.90894e-04, -1.32703e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
