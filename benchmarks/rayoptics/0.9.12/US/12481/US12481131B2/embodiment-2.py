"""US12481131B2/embodiment-2: wide-angle lens, 9 elements, 3.9 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.9 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.6, 1.0, (1.729, 54.7)),  # 1
    (4.31, 3.297, None),
    (34.07, 1.26, (1.946, 17.9)),
    (-51.86, 1.114, None),
    (-6.49, 4.0, (1.802, 44.3)),  # 5
    (-8.95, -0.133, None),
    (0.0, 0.233, None),  # 7: stop
    (9.2, 2.273, (1.729, 54.7)),
    (-7.46, 0.005, (1.514, 38.8)),
    (-7.46, 0.6, (1.808, 22.8)),  # 10
    (-168.88, 2.244, None),
    (6.59, 2.696, (1.788, 47.5)),
    (-51.03, 0.657, None),
    (0.0, 0.09, None),
    (-22.37, 0.6, (1.893, 20.4)),  # 15
    (-29.33, 0.571, None),
    (-27.47, 0.7, (1.946, 17.9)),
    (34.01, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.299, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-39.4556, 9.7647943e-04, 4.6862034e-04, -6.7972016e-05, 3.3114915e-06, -6.5794459e-08),
    16: (-43.2444, 3.8950194e-03, 5.0999656e-04, -5.3619313e-05, 2.2754707e-06, -6.1240152e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12, 8: 15, 9: 17}  # number: front surface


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
