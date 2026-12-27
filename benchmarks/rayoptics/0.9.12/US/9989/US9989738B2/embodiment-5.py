"""US9989738B2/embodiment-5: camera lens, 7 elements, 3.203 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.203 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.96097171, 1.969, (1.497, 81.61)),  # 1
    (10.39599694, 6.146, None),
    (-229.3410195, 1.904, (1.497, 81.61)),
    (6.98673679, 3.623, None),
    (264.1626899, 17.991, (1.497, 81.61)),  # 5
    (-12.23887589, 0.548, None),
    (0.0, -0.033, None),  # 7: stop
    (7.45194832, 6.733, (1.565, 58)),
    (-12.17704173, 0.92, None),
    (-97.08479942, 1.175, (1.65, 21.4)),  # 10
    (3.997636806, 0.347, None),
    (7.372512473, 4.836, (1.565, 58)),
    (-6.497106817, 0.672, None),
    (8.655647819, 1.599, (1.65, 21.4)),
    (7.051309567, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.9643296, 3.055168e-04, 1.712946e-06, 1.610786e-07, -4.083384e-09),
    9: (-34.36577, 2.552648e-04, -1.062064e-05, 1.410686e-08, -5.601852e-08),
    10: (50.0, -2.887487e-03, 5.453217e-05, -2.492231e-06, -7.705239e-08),
    11: (-4.006761, 1.498084e-04, 1.112795e-05, -1.03689e-06, -4.043957e-09),
    12: (-4.36359, 7.930885e-04, 3.395835e-05, -3.079624e-06, 8.110774e-08),
    13: (-0.6719681, -1.539691e-03, 2.056582e-04, -1.133207e-05, 2.683195e-07),
    14: (-17.04969, -2.281472e-03, -1.044372e-04, 7.86639e-06, -4.598509e-07),
    15: (-3.156108, -3.065258e-03, -9.033167e-05, 3.455927e-06, -3.608018e-08),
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
