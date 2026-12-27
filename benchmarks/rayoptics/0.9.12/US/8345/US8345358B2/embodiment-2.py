"""US8345358B2/embodiment-2: miniature camera lens, 5 elements, 5.06 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.06 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.9004, 0.5, (1.544, 55.9)),  # 1
    (1.60289, 2.584, None),
    (4.4743, 0.719, (1.544, 55.9)),
    (27.027, 0.063, None),
    (0.0, 0.0, None),  # 5: stop
    (5.881, 2.861, (1.62, 60.3)),
    (-5.881, 0.249, None),
    (-32.2581, 0.4, (1.634, 23.8)),
    (3.3545, 0.22, None),
    (5.0118, 1.021, (1.544, 55.9)),  # 10
    (-8.0911, 3.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 2.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.919767, 7.9321e-04, -1.11658e-03, 1.38186e-04, -6.70122e-06, 0.0, 0.0),
    2: (-0.914913, 1.97695e-02, -1.01271e-03, 4.77678e-04, -3.06769e-05, 0.0, 0.0),
    3: (0.0, 1.78951e-03, 1.84376e-03, -9.11364e-04, 1.83308e-04, 0.0, 0.0),
    4: (-99.0, -2.58009e-03, 2.6528e-03, -1.34106e-03, 2.63586e-04, 0.0, 0.0),
    8: (99.0, -3.78139e-02, 7.89218e-03, -1.07829e-03, -4.02626e-06, 3.89571e-06, -3.16608e-06),
    9: (-10.5548, -8.05331e-03, 1.25618e-03, 3.59354e-04, -8.84571e-05, 0.0, 0.0),
    10: (-8.78235, 8.56318e-03, 2.06395e-04, -1.76958e-04, 2.91877e-05, 0.0, 0.0),
    11: (-99.0, -9.80453e-03, 8.43274e-03, -1.67425e-03, 1.41778e-04, 0.0, 0.0),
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
