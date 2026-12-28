"""US12105355B2/table-14: wide-angle lens, 9 elements, 5.3 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 5.3 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.59, 0.8, (1.91, 35.25)),  # 1
    (9.08, 2.74, None),
    (14.2, 0.7, (1.88, 40.77)),
    (6.82, 5.02, None),
    (-24.04, 8.63, (1.52, 64.05)),  # 5
    (-9.0, 0.1, None),
    (9.3, 2.81, (1.71, 29.67)),
    (12.04, 4.06, None),
    (0.0, 0.1, None),  # 9: stop
    (41.27, 1.67, (1.5, 81.61)),  # 10
    (-10.01, 0.5, None),
    (10.19, 2.29, (1.5, 81.61)),
    (-7.92, 0.6, (1.85, 23.78)),
    (32.85, 1.37, None),
    (-12.72, 1.4, (1.81, 40.25)),  # 15
    (-7.19, 1.61, None),
    (-5.69, 0.8, (1.85, 23.78)),
    (-9.03, 2.0, None),
    (0.0, 0.3, (1.52, 64.17)),
    (0.0, 0.8, None),  # 20
    (0.0, 0.5, (1.52, 64.17)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (11.78259, 2.7e-05, -6.49e-07, 2.32e-08),
    6: (0.0, 2.72e-04, -2.43e-06, 2.2e-08),
    7: (0.0, -7.49e-05, 3.05e-06, 4.2e-08),
    8: (0.0, -2.59e-04, 1.52e-05, 1.72e-07),
    15: (0.0, -6.47e-04, -2.17e-05, 3.86e-07),
    16: (0.0, -3.55e-04, -1.67e-05, 4.51e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 13, 8: 15, 9: 17}  # number: front surface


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
