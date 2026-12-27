"""US10466442B2/embodiment-3: telephoto lens, 5 elements, 3.37 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 750.0
STOP = 1
EPD = 3.37 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.019, None),  # 1: stop
    (0.0, 0.325, (1.451, 67.8)),
    (0.0, 0.019, None),
    (0.0, 0.413, (1.508, 64.2)),
    (0.0, 0.1, None),  # 5
    (1.203, 0.683, (1.616, 23.3)),
    (6.908, 0.063, None),
    (1.772, 0.313, (1.634, 20.4)),
    (0.233, 0.013, (1.477, 53.2)),
    (0.252, 0.568, (1.616, 23.3)),  # 10
    (0.74, 0.556, None),
    (-2.1, 0.921, (1.535, 56)),
    (-0.86, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.42773, 3.3649e-02, 2.2413e-04, 3.3367e-02, -2.6452e-02),
    7: (10.516, 2.2401e-01, -1.5734e-01, -3.5707e-01, 2.6328e-01),
    8: (-25.06, 4.4862e-01, -3.5696e-01, -4.2475e-01, 2.1585e-01),
    9: (-1.3012, 2.0387e+00, 1.7235e+00, -2.695e+01, 0.0),
    10: (-1.187, 2.2397e+00, 5.6946e-01, -2.6834e+01, 0.0),
    11: (0.65143, 4.5217e-01, 2.1604e+00, -1.1941e+01, 5.2836e+01),
    12: (8.1623, -1.6541e-01, -3.6663e-01, 9.1205e-01, -6.6772e+00),
    13: (-0.52525, -1.0704e-01, -1.3288e-01, 9.8926e-02, -4.5545e-01),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 4: 10, 5: 12}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
