"""US9019631B2/embodiment-1: miniature camera lens, 2 elements, 2.93 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.93 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.098, None),  # 1: stop
    (1.169, 0.617, (1.535, 56.3)),
    (31.25, 0.542, None),
    (-4.906, 1.426, (1.65, 21.4)),
    (6.528, 0.3, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.414, -9.7597e-02, 1.6556e+00, -1.0401e+01, 2.7814e+01, -3.0023e+01, 0.0),
    3: (-1.0, -1.315e-01, -8.936e-01, 1.7536e+00, -3.3903e+00, 1.1591e+00, 0.0),
    4: (-15.582, -4.6681e-01, 5.5022e-01, -7.5208e+00, 2.5377e+01, -4.1918e+01, 0.0),
    5: (-30.0, -1.2441e-01, 1.6275e-01, -2.2289e-01, 1.675e-01, -6.8098e-02, 1.1267e-02),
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
