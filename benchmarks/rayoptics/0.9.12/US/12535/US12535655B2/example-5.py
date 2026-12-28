"""US12535655B2/example-5: microscope objective, 14 elements, 179.66 mm, NA 0.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 10.7796

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.9142, -0.008632, 0.001054, 0.0, 0.0),
    14: (-10.0, -0.0055712, 0.00028766, 0.0, 0.0),
    19: (-4.0935, 0.00010362, -2.8212e-07, 0.0, 0.0),
    20: (0.5413, 8.2327e-05, 2.1913e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.504, 4.12, 1.43985),  # 1
    (-174.307, 0.45, None),
    (8.276, 3.72, 1.43985),
    (-9.191, 0.7, 1.88815),
    (27.255, 3.36, None),  # 5
    (-7.556, 0.7, 1.88815),
    (6.695, 1.75, 1.67765),
    (-5.255, 0.21, None),
    (540.694, 1.71, 1.69417),
    (-3.1, 0.7, 1.88815),  # 10
    (2.857, 2.08, 1.59667),
    (-29.244, 1.2, None),
    (16.342, 1.0, 1.48915),
    (5.244, 0.23, None),
    (20.0, 2.19, 1.59911),  # 15
    (-3.119, 0.7, 1.88815),
    (10.511, 0.98, 1.57829),
    (3193.244, 12.32, None),
    (-34.38, 3.1, 1.51977),
    (-18.182, 0.2, None),  # 20
    (-83.9, 4.62, 1.88815),
    (-22.0, 3.0, None),
    (0.0, 0.17, 1.52321),
    (0.0, 3.20678, None),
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
out["fg1"] = float(build(ROWS[18:22], first=19).fl_obj)
out["fg2"] = float(build(ROWS[12:18], first=13).fl_obj)
out["fg3"] = float(build(ROWS[5:12], first=6).fl_obj)
out["fg4"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
