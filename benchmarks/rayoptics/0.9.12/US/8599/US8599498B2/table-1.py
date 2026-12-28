"""US8599498B2/table-1: miniature camera lens, 5 elements, 4.78 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.78 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.203828, 0.706, (1.535, 56.3)),  # 1
    (31.331598, 0.07, None),
    (1.575561, 0.3, (1.633, 23.4)),
    (0.890856, 0.348, None),
    (0.0, 0.07, None),  # 5: stop
    (66.628969, 0.968, (1.535, 56.3)),
    (-1.786499, 0.509, None),
    (4.388489, 0.37, (1.633, 23.4)),
    (4.274937, 0.721, None),
    (-2.513132, 0.547, (1.535, 56.3)),  # 10
    (-11.066002, 0.405, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.681, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.681086, -1.01218e-02, -7.13779e-03, 1.86517e-03, 2.5371e-04, -2.32282e-04, 0.0, 0.0),
    2: (-31.6681, -5.50419e-04, 5.83197e-03, -7.80844e-03, 2.12627e-03, -2.13953e-04, 0.0, 0.0),
    3: (-0.187112, -7.24541e-02, 6.33101e-02, -4.78058e-02, 6.31701e-03, -1.32038e-02, 0.0, 0.0),
    4: (-0.0219571, -1.55045e-01, 2.16154e-02, 7.19784e-03, -1.32792e-01, 8.10358e-02, 0.0, 0.0),
    6: (120.0, -1.91673e-02, -2.39311e-01, 9.41683e-01, -1.92252e+00, 1.53268e+00, 0.0, 0.0),
    7: (-1.07655, -1.5714e-01, -2.17454e-02, 7.66613e-02, -1.28179e-01, 2.89633e-02, 0.0, 0.0),
    8: (-57.3216, -1.15887e-01, -6.73354e-02, 7.92935e-02, -1.92935e-02, -1.69411e-02, 7.05214e-03, 0.0),
    9: (2.81429, -1.01651e-01, -3.10697e-02, 7.12996e-02, -4.41509e-02, 1.24805e-02, -1.39444e-03, 0.0),
    10: (0.0650563, 3.70497e-03, -9.8445e-03, 7.54775e-03, -1.44987e-03, 9.00981e-05, 1.95454e-05, -6.40712e-06),
    11: (13.6806, -5.10187e-02, 2.87925e-03, -1.13492e-03, 2.36065e-04, -3.62441e-05, -9.46202e-06, 4.49099e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
