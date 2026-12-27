"""US9671588B2/embodiment-1: miniature camera lens, 6 elements, 3.78 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.78 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.247, None),  # 1: stop
    (1.755, 0.3, (1.544, 55.9)),
    (1.662, 0.151, None),
    (2.133, 0.594, (1.544, 55.9)),
    (-4.662, 0.069, None),  # 5
    (-38.635, 0.265, (1.639, 23.5)),
    (2.83, 0.293, None),
    (3.671, 0.31, (1.633, 23.4)),
    (3.527, 0.33, None),
    (-12.309, 0.899, (1.544, 55.9)),  # 10
    (-1.035, 0.05, None),
    (2.468, 0.451, (1.544, 55.9)),
    (0.75, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.47, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.58403, -4.1244e-02, 8.8742e-03, 6.8214e-03, -1.5515e-02, 0.0, 0.0),
    3: (-1.7275, -8.7529e-02, 4.0028e-02, -3.618e-02, 0.0, 0.0, 0.0),
    4: (-7.683, 1.2639e-02, -5.2013e-02, -1.4139e-02, 9.2136e-03, 0.0, 0.0),
    5: (-90.0, -2.1623e-03, -1.9764e-01, 1.7852e-01, -5.454e-02, 0.0, 0.0),
    6: (89.992, 1.3639e-01, -4.2352e-01, 4.5265e-01, -2.1953e-01, 4.0773e-02, 0.0),
    7: (3.1605, 3.8318e-03, -1.1664e-01, 1.0855e-01, -5.8999e-02, 1.1469e-02, 0.0),
    8: (-59.209, -2.1805e-02, -3.237e-02, 4.3459e-03, 1.3091e-02, -5.2554e-03, 0.0),
    9: (-18.336, -7.9011e-02, 3.1538e-02, -2.1342e-02, -1.449e-02, 2.1447e-02, -5.3783e-03),
    10: (-3.347, 7.7778e-02, -1.2567e-01, 1.3643e-01, -9.6542e-02, 3.6315e-02, -5.4872e-03),
    11: (-5.5845, -5.0173e-02, 1.4292e-02, 9.6967e-03, -9.4547e-04, -1.0958e-03, 1.8051e-04),
    12: (-0.24679, -2.1999e-01, 6.7649e-02, -1.0551e-02, 9.7036e-04, -7.6596e-05, 4.1836e-06),
    13: (-4.3394, -9.0041e-02, 3.2227e-02, -8.5109e-03, 1.3883e-03, -1.3093e-04, 5.5499e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
