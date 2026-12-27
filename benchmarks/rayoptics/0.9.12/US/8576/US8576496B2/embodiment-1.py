"""US8576496B2/embodiment-1: camera lens, 2 elements, 2.79 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.79 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.069, None),  # 1: stop
    (1.34, 0.655, (1.544, 55.9)),
    (-13.281, 0.699, None),
    (-6.681, 1.08, (1.64, 23.3)),
    (5.3832, 0.125, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.1, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.11591, -1.6308e-01, 1.427e+00, -1.1228e+01, 3.8473e+01, -5.2707e+01, 0.0),
    3: (69.423, -1.4275e-01, -2.2112e-01, -4.6808e-01, 1.01e+00, -1.8597e+00, 0.0),
    4: (90.0, -3.4817e-01, -8.109e-01, 8.3358e+00, -4.692e+01, 1.1271e+02, -1.0848e+02),
    5: (-30.585, -1.1441e-01, 1.0362e-01, -1.9161e-01, 1.6215e-01, -6.9475e-02, 1.1739e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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
