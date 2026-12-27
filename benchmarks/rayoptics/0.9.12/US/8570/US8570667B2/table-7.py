"""US8570667B2/table-7: miniature camera lens, 3 elements, 4.26 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.26 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.321, None),  # 1: stop
    (-5.2001, 1.029, (1.522, 52.2)),
    (-1.2756, 0.967, None),
    (-0.50797, 0.345, (1.632, 23.4)),
    (-1.02095, 0.133, None),  # 5
    (1.7998, 1.352, (1.53, 55.8)),
    (-13.054, 1.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -8.30222e-02, -1.38442e-01, 1.3849e-01, -6.39086e-02, -5.54156e-01, 6.03165e-01, 0.0),
    3: (-0.47438, -1.88304e-02, -3.54292e-02, 1.28641e-02, 2.60823e-02, -2.53983e-02, -1.48256e-02, 1.41078e-02),
    4: (-1.80465, -1.88485e-02, 5.61154e-02, 2.05086e-03, -6.30718e-03, 1.14347e-03, -4.55778e-05, 0.0),
    5: (-2.89347, -9.74934e-03, 2.08438e-02, -4.82199e-03, 1.1879e-04, 5.02639e-04, -6.80252e-05, 0.0),
    6: (-11.7986, 1.66782e-02, -6.93189e-04, -7.12093e-04, 4.52054e-05, 1.62796e-05, -2.00247e-06, 0.0),
    7: (-1.0, 4.11951e-02, -2.63155e-03, -4.19446e-04, -1.20012e-04, 4.67463e-05, -3.65591e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
