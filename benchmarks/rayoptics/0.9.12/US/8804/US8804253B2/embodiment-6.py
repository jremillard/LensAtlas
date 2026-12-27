"""US8804253B2/embodiment-6: miniature camera lens, 5 elements, 4.23 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.23 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.192, None),  # 1: stop
    (1.57328, 0.522, (1.569, 71.3)),
    (8.5776, 0.103, None),
    (-11.7911, 0.275, (1.634, 23.8)),
    (7.3908, 0.13, None),  # 5
    (2.06725, 0.275, (1.544, 55.9)),
    (2.07191, 0.707, None),
    (18.747, 0.559, (1.544, 55.9)),
    (-3.4437, 0.387, None),
    (-30.9182, 0.685, (1.544, 55.9)),  # 10
    (2.24612, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.524072, -6.00458e-03, -1.73646e-02, -4.22009e-02, 2.11808e-02, -3.86145e-02, 0.0),
    3: (-1.0, -3.19196e-02, -1.01897e-01, -2.79502e-02, 1.25143e-01, -8.38965e-02, 0.0),
    4: (8.62106, 1.79681e-01, -1.90074e-01, 1.93282e-01, -5.50384e-02, -2.5003e-03, 0.0),
    5: (-1.0, 1.29569e-01, 4.24791e-02, 2.26998e-02, 2.42155e-02, -1.50838e-02, 0.0),
    6: (-1.6489, -2.57074e-01, 1.92882e-01, -1.71504e-01, 1.91775e-01, -3.99901e-02, 0.0),
    7: (-5.15045, -1.29521e-01, 3.33587e-02, 3.92944e-02, -2.98986e-02, 3.66977e-02, 4.24777e-04),
    8: (-1.0, 3.74251e-03, 2.22491e-02, -1.00815e-01, 1.101e-01, -5.83441e-02, 1.15391e-02),
    9: (-3.96485, 5.10663e-03, -1.10455e-02, 4.50787e-03, 6.27601e-03, -3.35486e-03, 3.16525e-04),
    10: (-1.0, -1.70262e-01, 1.17488e-02, 1.9973e-02, -3.69322e-03, 6.30742e-04, -2.48583e-04),
    11: (-0.955826, -1.62983e-01, 6.12811e-02, -2.10808e-02, 4.96922e-03, -6.85044e-04, 3.98711e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
