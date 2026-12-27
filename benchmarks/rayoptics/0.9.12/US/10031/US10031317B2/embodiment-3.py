"""US10031317B2/embodiment-3: miniature camera lens, 3 elements, 4.1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.071, 0.562, (1.544, 55.9)),  # 1
    (-21.834, 0.042, None),
    (0.0, 0.04, None),  # 3: stop
    (-49.982, 0.734, (1.639, 23.5)),
    (1.45, 0.877, None),  # 5
    (-1.296, 0.43, (1.614, 25.6)),
    (-1.533, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.738, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.953, 4.6598e-02, 2.9162e-01, -8.8018e-01, 1.44e+00, -8.4453e-01, 0.0),
    2: (-28.807, -1.4902e-02, 3.3203e-02, 9.2165e-02, -2.0531e-01, 2.5333e-02, 0.0),
    4: (90.0, -2.5988e-02, 1.0968e-01, -2.2558e-01, 4.0544e-01, -4.7403e-01, 0.0),
    5: (-61.739, 2.5578e+00, -2.1221e+01, 1.4656e+02, -5.9063e+02, 1.2666e+03, -1.0836e+03),
    6: (1.5098, -2.0719e-01, -5.5605e-01, 3.2986e+00, -1.0241e+01, 1.3739e+01, -3.3679e+00),
    7: (0.34679, -1.6727e-01, -2.1222e-01, 8.0169e-01, -1.5422e+00, 1.1937e+00, -2.838e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
