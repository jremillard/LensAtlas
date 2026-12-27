"""US10162157B2/embodiment-3: camera lens, 7 elements, 20.214 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 20.214 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.796, None),  # 1: stop
    (8.268426898, 5.461, (1.565, 58)),
    (-147.575233, 0.05, None),
    (13.07739329, 1.787, (1.55, 56.5)),
    (26.87055288, 0.541, None),  # 5
    (-99.53025223, 0.653, (1.661, 20.4)),
    (7.146444034, 1.093, None),
    (18.48849942, 0.3, (1.661, 20.4)),
    (73.34135708, 1.807, None),
    (-40.40964071, 0.868, (1.661, 20.4)),  # 10
    (-36.54717581, 2.517, None),
    (-468.8907206, 2.231, (1.661, 20.4)),
    (-14.47433085, 1.392, None),
    (-6.008669589, 0.3, (1.565, 54.5)),
    (-19.74823365, 0.5, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 1.813, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1026013, -1.724565e-05, -7.504134e-07, 6.222329e-09, -3.447995e-10),
    3: (24.97493, 1.635694e-04, -1.012046e-06, 1.559585e-08, 1.420786e-11),
    4: (0.03915355, -2.152556e-04, 3.830575e-06, 6.203744e-08, 2.921455e-09),
    5: (3.585342, -3.702914e-05, -4.990056e-06, 2.189076e-07, -2.244198e-09),
    6: (-50.0, 3.968079e-04, -4.595278e-06, -1.768004e-07, 5.759497e-09),
    7: (0.7423193, -1.026346e-03, 1.112878e-05, -1.597546e-06, 1.454611e-08),
    8: (4.379919, -1.122137e-04, -1.407946e-06, -8.776235e-08, -3.124369e-08),
    9: (50.0, 8.692793e-04, 1.781497e-05, 3.958425e-08, 3.182176e-08),
    10: (43.94348, -9.57701e-04, -4.213231e-06, 5.543165e-07, -3.107886e-08),
    11: (46.61528, -1.191368e-03, -3.848471e-06, 4.884742e-07, -2.261991e-08),
    12: (50.0, -7.86033e-04, -2.697539e-05, -8.972225e-08, -7.461242e-09),
    13: (-15.26903, -6.123621e-04, -1.219225e-05, -6.019655e-08, 6.910161e-10),
    14: (-4.404138, -1.828619e-04, 3.528622e-06, -1.396472e-08, 8.636526e-11),
    15: (-38.37931, -3.177269e-04, -2.168652e-06, -5.038732e-08, 3.280701e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
