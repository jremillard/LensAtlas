"""US8503112B2/embodiment-8: miniature camera lens, 4 elements, 4.03 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.03 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.1782, 0.607, (1.53, 55.8)),  # 1
    (10.7822, 0.205, None),
    (0.0, 0.415, None),  # 3: stop
    (8.3333, 0.365, (1.53, 55.8)),
    (2.78686, 0.366, None),  # 5
    (30.3861, 1.9, (1.544, 55.9)),
    (-1.35813, 0.07, None),
    (2.16716, 0.693, (1.65, 21.4)),
    (1.03862, 1.2, None),
    (0.0, 0.7, (1.517, 64.2)),  # 10
    (0.0, 0.409, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.72089, 2.81495e-03, -1.15658e-02, 1.04845e-02, -4.48285e-03, -5.43888e-04, 0.0, 0.0),
    2: (-1.0, -4.90901e-03, -1.13992e-02, 3.22609e-03, -5.10952e-03, 3.66762e-04, 0.0, 0.0),
    4: (-75.6655, -1.46859e-01, 3.65701e-02, -4.17302e-02, -1.54929e-03, -3.48922e-03, 0.0, 0.0),
    5: (-6.73479, -7.33624e-02, 1.4234e-02, -4.27448e-03, -9.74686e-04, 4.24326e-05, 0.0, 0.0),
    6: (83.0, 3.8179e-02, -4.32297e-02, 3.13481e-02, -1.4952e-02, 4.25207e-03, -6.47099e-04, 4.0568e-05),
    7: (-2.66682, -3.11598e-02, 1.71945e-03, -4.3265e-05, -1.01871e-04, 2.56405e-05, 4.07821e-06, 0.0),
    8: (-8.63869, -2.61193e-02, -2.07487e-03, 4.42023e-04, -4.54169e-06, -7.85633e-06, 1.66307e-06, -7.41423e-08),
    9: (-3.66518, -2.67245e-02, 2.00145e-03, 1.09789e-04, -7.66139e-05, 1.24032e-05, -9.82139e-07, 3.67763e-08),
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
