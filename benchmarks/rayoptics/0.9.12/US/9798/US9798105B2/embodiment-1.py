"""US9798105B2/embodiment-1: wide-angle lens, 4 elements, 0.75 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.75 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.04, 0.933, (1.544, 56)),  # 1
    (1.494, 0.6, None),
    (-52.992, 1.015, (1.66, 20.4)),
    (31.999, 0.05, None),
    (0.0, 0.05, None),  # 5: stop
    (0.816, 0.756, (1.544, 56)),
    (-0.432, 0.05, None),
    (-1.307, 0.306, (1.634, 23.8)),
    (1.062, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.1, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.387, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-25.529, 2.8433e-02, -2.6804e-03, 7.1141e-05, 7.6065e-06),
    2: (-19.265, 1.0078e+00, -1.5933e+00, 2.1366e+00, 0.0),
    3: (50.0, -4.3301e-01, 6.3184e-01, -1.8349e+00, 2.1217e+00),
    4: (50.0, -1.5104e+00, 1.1791e+01, -8.8323e+01, 3.7243e+02),
    6: (-5.7204, -5.8782e-01, 4.4975e+00, -2.9208e+01, 0.0),
    7: (-1.9948, 9.7538e-01, -1.0856e+01, 3.1737e+01, -4.7385e+01),
    8: (1.3311, 2.3818e-01, -3.1403e+00, -8.7568e+00, 3.5807e+01),
    9: (-18.402, -5.6427e-01, 1.6136e+00, -3.9347e+00, 4.3086e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
