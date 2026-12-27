"""US9857565B2/embodiment-4: camera lens, 7 elements, 3.257 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.28707842, 1.969, (1.517, 64.2)),  # 1
    (10.41156546, 6.619, None),
    (-65.82335914, 1.974, (1.564, 60.67)),
    (7.136976416, 3.231, None),
    (109.5394495, 19.548, (2.001, 29.13)),  # 5
    (-14.7634052, 0.617, None),
    (0.0, -0.567, None),  # 7: stop
    (6.668913005, 6.099, (1.497, 81.61)),
    (-7.080243238, 0.054, None),
    (-7.05809847, 0.745, (2.003, 19.32)),  # 10
    (13.8862266, 1.031, None),
    (11.40339084, 3.137, (2.001, 29.13)),
    (-14.24978733, 1.359, None),
    (18.3304549, 2.665, (1.65, 21.4)),
    (14.33265272, 1.2, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (2.346981, -2.241803e-03, -4.842667e-05, -3.019976e-06, 6.197369e-08),
    15: (-2.086054, -3.780031e-04, -9.343606e-05, 1.443111e-06, -6.493857e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
