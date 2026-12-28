"""US12535655B2/example-4: microscope objective, 12 elements, 143.46 mm, NA 0.037. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 10.616

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.7104e-05, 6.4543e-08, 2.3992e-09, 0.0),
    16: (0.0, 5.2267e-05, 1.4478e-06, -1.2305e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.477, 3.35, 1.43985),  # 1
    (-18.24, 0.6, 1.85902),
    (-92.668, 0.2, None),
    (8.832, 2.8, 1.53006),
    (-61.103, 3.35, None),  # 5
    (-18.197, 0.71, 1.88815),
    (4.76, 2.45, 1.59667),
    (-9.595, 0.77, None),
    (-15.158, 0.63, 1.88815),
    (4.066, 3.0, 1.67765),  # 10
    (-4.087, 0.65, 1.88815),
    (26.063, 8.76, None),
    (-15.335, 1.9, 1.70442),
    (-7.129, 1.01, 1.91137),
    (10.237, 4.24, 1.69473),  # 15
    (-23.675, 6.41, None),
    (-54.391, 5.26, 1.82017),
    (-14.565, 3.1, None),
    (0.0, 0.17, 1.52626),
    (0.0, 0.31285, None),  # 20
]


def build(rows, distance=1e10, first=1):  # first: number in the lens
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
        if first + number - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + number - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["fg1"] = float(build(ROWS[16:18], first=17).fl_obj)
out["fg2"] = float(build(ROWS[12:16], first=13).fl_obj)
out["fg3"] = float(build(ROWS[5:12], first=6).fl_obj)
out["fg4"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
