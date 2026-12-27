"""US8576496B2/embodiment-4: miniature camera lens, 2 elements, 2.73 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.73 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.046, None),  # 1: stop
    (1.562, 1.072, (1.632, 63.8)),
    (-14.055, 0.522, None),
    (-22.458, 0.938, (1.64, 23.3)),
    (2.931, 0.3, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.275, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13991, -1.8472e-01, 1.8226e+00, -1.1998e+01, 3.7215e+01, -4.4782e+01, 0.0),
    3: (-10.286, -1.9108e-01, -1.6319e-02, -9.7195e-01, 1.8261e+00, -1.4591e+00, 0.0),
    4: (-1.0, -4.474e-01, -1.698e+00, 1.1432e+01, -4.7935e+01, 9.632e+01, -8.8882e+01),
    5: (-4.4192, -2.2656e-01, 1.7233e-01, -1.8424e-01, 1.2943e-01, -5.7653e-02, 1.1441e-02),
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
