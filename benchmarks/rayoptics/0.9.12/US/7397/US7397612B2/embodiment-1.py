"""US7397612B2/embodiment-1: miniature camera lens, 3 elements, 2.32 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.32 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.35732, 2.566, (1.583, 30.2)),  # 1
    (0.63578, 0.504, None),
    (0.0, 0.1, None),  # 3: stop
    (3.3306, 0.8, (1.543, 60.3)),
    (-0.79612, 0.07, None),  # 5
    (-0.94612, 0.509, (1.53, 55.8)),
    (-0.94544, 0.7, None),
    (0.0, 0.3, (1.517, 64.1)),
    (0.0, 0.5, None),
    (0.0, 0.5, (1.497, 81.6)),  # 10
    (0.0, 0.248, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.2116e-04, 1.78461e-03, -5.18023e-04, 7.4124e-05, 0.0, 0.0),
    2: (-0.907099, 4.96825e-01, 7.77828e-01, 1.24805e+00, 5.07108e+00, -2.03344e-06, 0.0),
    4: (0.0, -1.50601e-01, -4.05584e-02, -7.43785e-01, 1.14642e+00, 4.17264e-01, -1.76854e+00),
    5: (-0.508201, 1.98434e-02, 5.52466e-01, -1.35823e+00, 1.10492e+00, -1.00791e-02, 0.0),
    6: (0.0, 1.58606e-01, 5.63126e-01, -1.20772e-02, 1.51556e-01, 0.0, 0.0),
    7: (-1.12459, -1.90327e-02, 1.921e-02, 1.80596e-01, 5.8037e-02, 0.0, 0.0),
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
