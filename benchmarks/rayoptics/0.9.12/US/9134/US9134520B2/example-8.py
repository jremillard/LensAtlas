"""US9134520B2/example-8: microscope objective, 16 elements, 2.003 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.8042

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    16: (0.0, 2.5e-08, -6.08882e-14, 2.46978e-16, 1.96414e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.858, 0.7, 1.6134),  # 1
    (3.931, 2.0, 1.80518),
    (-5.609, 0.8, 1.713),
    (7.015, 10.5, None),
    (-11.538, 1.0, 1.6134),  # 5
    (13.696, 5.3, 1.49782),
    (-5.909, 1.65, 1.72047),
    (-12.594, 0.2, None),
    (-110.8, 1.0, 1.6727),
    (29.639, 4.7, 1.49782),  # 10
    (-20.683, 0.2, None),
    (-2747.644, 5.0, 1.49782),
    (-17.614, 1.2, 1.6134),
    (27.0, 3.2, 1.49782),
    (0.0, 0.2, 1.5276),  # 15
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),
    (0.0, 3.0, 1.603),
    (-28.628, 0.1, None),
    (28.903, 1.4, 1.6134),  # 20
    (19.0, 5.8, 1.49782),
    (-37.0, 0.1, None),
    (15.323, 3.65, 1.49782),
    (35.273, 0.1, None),
    (8.907, 3.05, 1.788),  # 25
    (12.14, 8.824, None),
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
out["fg1"] = float(build(ROWS[19:26], first=20).fl_obj)
out["fg2"] = float(build(ROWS[4:19], first=5).fl_obj)
out["fg3"] = float(build(ROWS[0:4]).fl_obj)
print(json.dumps(out))
