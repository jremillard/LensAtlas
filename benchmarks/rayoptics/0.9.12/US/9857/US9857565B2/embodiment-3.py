"""US9857565B2/embodiment-3: camera lens, 7 elements, 4.258 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.258 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.38081421, 2.135, (1.517, 64.2)),  # 1
    (10.35294606, 6.457, None),
    (-92.78798953, 1.854, (1.517, 64.2)),
    (9.699387292, 3.3, None),
    (603.718031, 15.871, (1.923, 20.88)),  # 5
    (-38.67093408, 5.605, None),
    (0.0, 0.213, None),  # 7: stop
    (12.95142318, 8.596, (1.497, 81.61)),
    (-10.59258829, 0.176, None),
    (-10.2758272, 0.817, (2.003, 19.32)),  # 10
    (-21.74993939, 0.361, None),
    (11.39458955, 5.366, (1.639, 44.87)),
    (-77.02360185, 2.89, None),
    (10.17998513, 2.352, (1.65, 21.4)),
    (8.62028362, 1.3, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.416, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-9.090123, 2.818727e-04, -4.13083e-05, -1.401488e-07, 1.142748e-08),
    15: (-7.836512, 1.291554e-03, -7.390155e-05, 1.130612e-06, 2.350505e-09),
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
