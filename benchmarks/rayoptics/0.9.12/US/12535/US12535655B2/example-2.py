"""US12535655B2/example-2: microscope objective, 13 elements, 143.68 mm, NA 0.039. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 11.207

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00010692, -1.2642e-06, -1.027e-08, 0.0),
    5: (0.0, 9.4556e-05, -9.3031e-07, 4.8606e-09, 0.0),
    16: (0.0, 0.00054503, 5.1281e-06, -7.8971e-08, 0.0),
    17: (0.0, 0.00037484, 3.0582e-06, -1.0117e-07, 5.3883e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.22, 4.36, 1.43985),  # 1
    (-17.83, 0.7, 1.88815),
    (71.094, 0.2, None),
    (10.131, 3.22, 1.58547),
    (-22.986, 3.39, None),  # 5
    (-21.127, 0.6, 1.83945),
    (4.775, 2.9, 1.59667),
    (-8.344, 0.2, None),
    (-13.701, 0.6, 1.88815),
    (4.4, 3.8, 1.59667),  # 10
    (-3.638, 0.65, 1.82017),
    (-42.479, 6.64, None),
    (-19.999, 0.95, 1.8976),
    (7.5, 2.7, 1.67765),
    (-69.025, 2.1, None),  # 15
    (-9.336, 1.5, 1.81078),
    (-22.5, 5.0, None),
    (-28.171, 2.4, 1.82017),
    (-15.738, 0.2, None),
    (-30.523, 4.0, 1.82017),  # 20
    (-14.428, 3.1, None),
    (0.0, 0.17, 1.52626),
    (0.0, -0.00805, None),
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
out["fg1"] = float(build(ROWS[17:21], first=18).fl_obj)
out["fg2"] = float(build(ROWS[12:17], first=13).fl_obj)
out["fg3"] = float(build(ROWS[5:12], first=6).fl_obj)
out["fg4"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
