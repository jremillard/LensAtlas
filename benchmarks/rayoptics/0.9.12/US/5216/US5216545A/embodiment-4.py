"""US5216545A/embodiment-4: microscope objective, 6 elements, 8.374 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.70408

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.5105e-05, 2.4301e-07, -8.8068e-09, -9.8158e-11),
    9: (0.0, 0.012599, 0.0033382, -0.00081978, 0.00086799),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (40.9569, 2.7, 1.618),  # 1
    (-14.6711, 1.31, 1.744),
    (147.5105, 20.715, None),
    (12.8008, 3.2, 1.618),
    (-9.7602, 1.02, 1.74),  # 5
    (137.6139, 0.1, None),
    (5.8065, 2.32, 1.883),
    (0.0, 4.8975, 1.7618),
    (3.9653, 1.895, None),
    (0.0, -0.307, None),  # 10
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
print(json.dumps(out))
