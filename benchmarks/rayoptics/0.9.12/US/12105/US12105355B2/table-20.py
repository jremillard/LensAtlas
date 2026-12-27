"""US12105355B2/table-20: camera lens, 9 elements, 5.3 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 5.3 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.13, 0.8, (1.91, 35.25)),  # 1
    (6.81, 1.8, None),
    (9.08, 0.7, (1.88, 40.77)),
    (5.4, 4.96, None),
    (-7.78, 3.11, (1.52, 64.05)),  # 5
    (-6.31, 0.1, None),
    (6.67, 2.11, (1.71, 29.67)),
    (10.14, 3.0, None),
    (0.0, 0.1, None),  # 9: stop
    (13.09, 1.41, (1.5, 81.61)),  # 10
    (-9.24, 0.5, None),
    (19.36, 2.28, (1.5, 81.61)),
    (-5.01, 0.6, (1.85, 23.78)),
    (-23.86, 0.61, None),
    (-6.65, 1.12, (1.81, 40.25)),  # 15
    (-5.25, 0.93, None),
    (-5.47, 0.8, (1.85, 23.78)),
    (-9.02, 2.0, None),
    (0.0, 0.3, (1.52, 64.17)),
    (0.0, 2.08, None),  # 20
    (0.0, 0.5, (1.52, 64.17)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (1.078, 7.67e-04, -5.67e-05, 1.85e-06),
    6: (0.0, 1.64e-04, 7.15e-06, 2.14e-07),
    7: (0.0, -7.08e-04, -6.32e-07, 3.05e-06),
    8: (0.0, -5.78e-04, -1.26e-05, 8.43e-06),
    15: (0.0, 2.31e-04, 1.31e-04, 1.85e-07),
    16: (0.0, 8.07e-04, 6.72e-05, 3.66e-06),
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
# From surface 18, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[17:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
