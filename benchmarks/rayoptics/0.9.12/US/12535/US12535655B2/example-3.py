"""US12535655B2/example-3: microscope objective, 12 elements, 143.45 mm, NA 0.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 11.476

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.8685e-05, -3.7086e-07, 8.1766e-10, 0.0),
    5: (0.0, 0.00018132, -8.5952e-07, 3.0572e-09, 0.0),
    15: (0.0, -1.4826e-05, 1.7563e-06, -1.2432e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.34, 4.0, 1.43985),  # 1
    (-26.569, 1.2, 1.8976),
    (53.885, 0.2, None),
    (8.621, 3.35, 1.58547),
    (-33.797, 2.8, None),  # 5
    (-18.609, 0.8, 1.88815),
    (4.75, 3.2, 1.59667),
    (-8.398, 0.2, None),
    (-14.755, 0.7, 1.88815),
    (3.963, 3.7, 1.67765),  # 10
    (-3.684, 0.7, 1.88815),
    (-488.869, 7.81, None),
    (-19.587, 1.1, 1.83945),
    (8.144, 1.74, 1.69473),
    (16.17, 7.01, None),  # 15
    (-60.759, 4.1, 1.49846),
    (-13.858, 0.2, None),
    (-33.534, 3.3, 1.82017),
    (-16.243, 3.1, None),
    (0.0, 0.17, 1.52626),  # 20
    (0.0, 0.42585, None),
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
