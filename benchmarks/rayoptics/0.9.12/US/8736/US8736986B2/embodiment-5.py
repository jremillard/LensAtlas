"""US8736986B2/embodiment-5: miniature camera lens, 2 elements, 3.11 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.11 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.178, 0.57, (1.592, 68.4)),  # 1
    (-13.147, 0.1, None),
    (0.0, 0.772, None),  # 3: stop
    (5.613, 1.258, (1.634, 23.8)),
    (3.431, 0.45, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.456, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.4638, -3.8849e-02, -1.3785e-01, -3.1973e-01, 7.0074e-01, -9.3034e-01, 4.0173e-01, 0.0),
    2: (-82.608, -2.229e-01, -9.2221e-02, -6.4812e-01, 3.2215e+00, -4.0775e+00, -2.6564e-06, 0.0),
    4: (47.616, -2.3509e-01, 4.4553e-02, -1.0146e+00, 2.6667e+00, -4.1085e+00, 1.6653e+00, 0.0),
    5: (-2.3639, -3.5376e-02, -7.7705e-02, 7.2255e-02, -5.0322e-02, 1.8638e-02, -3.2791e-03, 1.4621e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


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
