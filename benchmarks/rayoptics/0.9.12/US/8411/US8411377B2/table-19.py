"""US8411377B2/table-19: miniature camera lens, 4 elements, 2.2 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.2 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.55569, 0.329, (1.544, 55.9)),  # 1
    (-2.11337, -0.041, None),
    (0.0, 0.445, None),  # 3: stop
    (-1.02655, 0.293, (1.544, 55.9)),
    (-0.98063, 0.1, None),  # 5
    (-1.35529, 0.392, (1.544, 55.9)),
    (-1.27213, 0.04, None),
    (1.92172, 0.651, (1.634, 23.8)),
    (1.02868, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-50.0, 2.64285e-02, -1.53304e+00, 1.77197e+00, -9.82509e+00, 3.02281e+01, -5.47439e+01),
    2: (4.48476, -3.67548e-01, 1.28552e+00, -1.66155e+01, 6.99811e+01, -9.51422e+01, -5.07121e+01),
    4: (-1.0, -4.15842e-01, 2.91656e+00, 6.99294e-01, -7.56293e+01, 2.91917e+02, -3.34071e+02),
    5: (0.846549, 9.1964e-01, -9.18498e-01, 4.98548e-01, 5.23165e-01, -1.10786e+01, 2.76037e+01),
    6: (-37.9381, 5.23072e-01, 2.08744e+00, -1.8536e+01, 5.21574e+01, -7.26997e+01, 3.91002e+01),
    7: (-28.4296, -3.89676e-01, 1.92783e+00, -4.30613e+00, 3.61794e+00, -1.76083e+00, 1.24751e-01),
    8: (1.65013, -6.16015e-01, -2.93905e-01, 9.09998e-01, -8.19278e-01, -1.43524e+00, 6.64409e-01),
    9: (-5.90907, -2.63883e-01, 1.71047e-01, -1.21653e-01, 5.01993e-02, -1.66989e-02, 3.76175e-03),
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
