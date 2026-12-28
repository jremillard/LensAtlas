"""US9134520B2/example-2: microscope objective, 10 elements, 3.967 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.3472

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    8: (0.0, 2.92088e-08, -1.20938e-13, 1.83902e-16, 3.40027e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.383, 2.9, 1.75692),  # 1
    (13.0, 3.7, 1.84666),
    (-17.77, 28.2, None),
    (49.958, 4.0, 1.49782),
    (-12.389, 1.2, 1.66755),  # 5
    (10.999, 3.0, 1.49782),
    (0.0, 0.2, 1.5276),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),
    (0.0, 1.3, 1.5168),  # 10
    (-36.594, 0.2, None),
    (12.303, 5.9, 1.49782),
    (-15.062, 1.3, 1.79504),
    (-49.789, 0.2, None),
    (11.202, 5.5, 1.49782),  # 15
    (79.653, 0.1, None),
    (4.398, 4.3, 1.90265),
    (2.722, 1.71, None),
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
out["fg1"] = float(build(ROWS[11:18], first=12).fl_obj)
out["fg2"] = float(build(ROWS[3:11], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
