"""US7848027B2/example-2: microscope objective, 9 elements, 10 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 3.87597e-08, -2.81455e-14, 7.25117e-16, 1.14725e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.065, 1.0, 1.717),  # 1
    (9.928, 3.02, 1.785),
    (369.424, 8.7, None),
    (0.0, 2.0, 1.517),
    (0.0, 0.2, 1.528),  # 5
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 2.0, 1.517),
    (0.0, 3.0, None),
    (-1988.395, 1.21, 1.717),  # 10
    (48.109, 5.5, 1.498),
    (-18.485, 1.0, None),
    (52.955, 5.5, 1.498),
    (-17.807, 1.19, 1.757),
    (-75.78, 0.2, None),  # 15
    (32.74, 3.31, 1.603),
    (164.215, 0.21, None),
    (16.983, 4.8, 1.835),
    (0.0, 1.94, 1.72),
    (26.11, 16.2, None),  # 20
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
print(json.dumps(out))
