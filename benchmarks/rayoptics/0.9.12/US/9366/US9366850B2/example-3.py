"""US9366850B2/example-3: microscope objective, 11 elements, 4 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 6.25e-08, -3.43765e-11, 5.81951e-19, 3.38276e-20, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.227, 0.8, 1.603),  # 1
    (3.896, 1.7, 1.80518),
    (12.85, 8.0, None),
    (0.0, 2.0, 1.5168),
    (0.0, 0.2, 1.5276),  # 5
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),
    (0.0, 2.0, 1.5168),
    (0.0, 1.0, None),
    (-18.157, 1.0, 1.7725),  # 10
    (15.658, 5.5, 1.49782),
    (-6.48, 1.2, 1.76684),
    (-10.728, 0.2, None),
    (256.938, 4.5, 1.603),
    (-13.432, 1.0, 1.744),  # 15
    (30.745, 5.0, 1.49782),
    (-22.36, 0.2, None),
    (35.44, 1.2, 1.7495),
    (22.0, 5.0, 1.49782),
    (-22.922, 0.2, None),  # 20
    (17.326, 2.9, 1.72916),
    (65.565, 20.5, None),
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
out["fg1"] = float(build(ROWS[3:22], first=4).fl_obj)
out["fg2"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
