"""US12535655B2/table-1: microscope objective, 12 elements, 143.51 mm, NA 0.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 11.4808

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.0046e-05, -2.223e-07, 1.826e-08, 0.0),
    5: (0.0, 0.00025697, -1.1691e-07, -1.5505e-08, 0.0),
    13: (0.0, 0.00018596, -3.1883e-06, 7.1835e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.571, 4.13, 1.43985),  # 1
    (-31.187, 1.2, 1.8976),
    (31.187, 0.2, None),
    (8.025, 3.35, 1.58487),
    (-30.0, 2.76, None),  # 5
    (-13.301, 0.8, 1.88815),
    (4.463, 3.25, 1.59667),
    (-8.319, 0.35, None),
    (-18.002, 0.68, 1.85646),
    (3.73, 3.66, 1.67765),  # 10
    (-3.73, 0.68, 1.79196),
    (32.773, 7.22, None),
    (-14.846, 1.1, 1.80944),
    (7.096, 2.5, 1.5343),
    (46.993, 7.0, None),  # 15
    (-56.368, 3.68, 1.6052),
    (-15.11, 0.2, None),
    (-33.577, 3.15, 1.82017),
    (-17.033, 3.3, None),
    (0.0, 0.17, 1.52626),  # 20
    (0.0, 0.26045, None),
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
out["fg1"] = float(build(ROWS[15:19], first=16).fl_obj)
out["fg2"] = float(build(ROWS[12:15], first=13).fl_obj)
out["fg3"] = float(build(ROWS[5:12], first=6).fl_obj)
out["fg4"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
