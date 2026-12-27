"""US9042037B2/embodiment-6: miniature camera lens, 4 elements, 2.1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.1 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.111, None),  # 1: stop
    (1.92, 0.794, (1.514, 56.8)),
    (-2.239, 0.311, None),
    (-0.559, 0.276, (1.639, 23.5)),
    (-0.599, 0.05, None),  # 5
    (-2.0, 0.683, (1.535, 55.7)),
    (-0.591, 0.186, None),
    (-1.669, 0.25, (1.639, 23.5)),
    (1.278, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.151, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.8227, 2.7932e-02, -2.4028e-02, -8.234e-01, 9.7429e-01, 2.284e+00, -8.3076e+00, -3.1123e-01),
    3: (4.839, -1.7059e-01, -1.1092e-01, 1.569e-01, -7.5909e-01, -5.5187e-01, 3.1038e+00, -2.5943e+00),
    4: (-1.4234, 9.989e-02, -1.2248e-01, -1.6176e+00, 6.2628e+00, -7.991e+00, 1.9248e-01, 4.1815e+00),
    5: (-3.1562, 8.2149e-01, -2.3047e+00, 2.203e+00, 2.6451e-01, -1.1796e+00, -3.4317e-01, 5.9502e-01),
    6: (-27.975, 1.3593e+00, -3.7996e+00, 7.5456e+00, -1.155e+01, 1.1823e+01, -7.1848e+00, 1.9175e+00),
    7: (-2.9341, 1.4993e-01, 1.2121e+00, -2.4073e+00, 9.454e-01, 1.1908e+00, -1.3573e+00, 4.1158e-01),
    8: (-9.8833, 1.6481e+00, -3.8893e+00, 5.6239e+00, -5.6845e+00, 3.5408e+00, -1.1795e+00, 1.6014e-01),
    9: (-1.7507, 2.5995e-01, -6.9828e-01, 6.1237e-01, -3.19e-01, 1.0533e-01, -2.0069e-02, 1.6508e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
