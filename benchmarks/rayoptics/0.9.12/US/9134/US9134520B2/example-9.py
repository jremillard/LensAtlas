"""US9134520B2/example-9: microscope objective, 11 elements, 4.014 mm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.6126

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    10: (0.0, 6.24941e-08, -1.04769e-13, 1.68555e-16, 1.96387e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.911, 1.85, 1.603),  # 1
    (4.55, 1.8, 1.80518),
    (14.824, 12.5, None),
    (-28.782, 1.0, 1.717),
    (14.111, 6.0, 1.49782),  # 5
    (-7.25, 1.5, 1.67003),
    (-15.092, 0.3, None),
    (0.0, 1.5, 1.5168),
    (0.0, 0.2, 1.5276),
    (0.0, 0.0, 10001.0),  # 10
    (0.0, 0.2, 1.5569),
    (0.0, 1.0, 1.5168),
    (0.0, 0.3, None),
    (200.0, 4.5, 1.603),
    (-26.032, 1.0, 1.64769),  # 15
    (19.42, 5.2, 1.603),
    (-30.223, 0.2, None),
    (39.899, 1.2, 1.62004),
    (24.538, 3.5, 1.603),
    (-71.472, 0.2, None),  # 20
    (17.39, 3.0, 1.8044),
    (57.3, 17.83, None),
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
out["fg1"] = float(build(ROWS[17:22], first=18).fl_obj)
out["fg2"] = float(build(ROWS[3:17], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
