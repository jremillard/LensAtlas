"""US8879169B2/embodiment-6: miniature camera lens, 3 elements, 1.64 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.64 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.037, None),  # 1: stop
    (0.798, 0.545, (1.514, 56.8)),
    (15.728, 0.17, None),
    (-0.559, 0.181, (1.633, 23.4)),
    (-1.1, 0.03, None),  # 5
    (0.607, 0.535, (1.514, 56.8)),
    (0.9, 0.2, None),
    (0.0, 0.1, (1.491, 52.6)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.06, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.826, 3.0011e+00, -2.3432e+01, 1.7258e+02, -7.0543e+02, 4.8799e+02, 0.0),
    3: (0.0, 1.2978e-01, -1.2237e+01, 5.3713e+01, -2.544e+02, 1.6541e+02, 0.0),
    4: (0.42639, 4.9898e+00, -4.5047e+01, 2.3387e+02, -4.7041e+02, 1.0946e+02, 0.0),
    5: (-2.4585, -7.6669e-01, 3.1551e+00, -1.7702e+01, 1.7629e+02, -3.4664e+02, 0.0),
    6: (-9.3206, -9.1142e-01, 2.0806e+00, -2.0438e+00, 8.1875e-01, 4.7063e-02, -1.3014e-01),
    7: (-5.5852, -2.8255e-01, 1.9539e-01, 6.9216e-02, -2.6072e-01, 2.0213e-01, -6.0054e-02),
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
