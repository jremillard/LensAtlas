"""US9507124B2/embodiment-10: wide-angle lens, 4 elements, 0.96 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.96 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.229, 0.36, (1.535, 55.7)),  # 1
    (0.864, 0.658, None),
    (0.0, 0.05, None),  # 3: stop
    (128.501, 0.555, (1.535, 55.7)),
    (-2.35, 0.166, None),  # 5
    (0.945, 0.968, (1.544, 55.9)),
    (-0.53, 0.03, None),
    (-1.339, 0.23, (1.65, 21.4)),
    (1.815, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.5404, 1.4191e+00, -2.9536e+00, 4.8713e+00, -4.305e+00, 1.488e+00, 0.0, 0.0),
    2: (-0.45008, 3.0543e+00, -4.4701e+00, 2.7637e-01, 6.5816e+01, -1.3649e+02, 0.0, 0.0),
    4: (90.0, -1.0233e+00, 7.5416e+00, -7.3017e+01, 1.0312e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (5.9716, -1.2944e+00, 2.9471e-01, 3.4244e+00, -1.2323e+01, 3.9044e+00, -1.7012e+00, 0.0),
    6: (-7.9977, 4.327e-02, -1.2906e-01, -4.8833e-01, 1.2577e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-4.0118, 4.3414e-01, -2.4343e+00, 5.2589e+00, -6.0785e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (-0.50552, 1.5736e+00, -9.6931e+00, 2.359e+01, -2.7814e+01, 1.1409e+01, 4.9209e+00, -4.0189e+00),
    9: (-48.328, 7.6222e-01, -4.182e+00, 1.0058e+01, -1.3757e+01, 1.1016e+01, -4.8401e+00, 9.1212e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
