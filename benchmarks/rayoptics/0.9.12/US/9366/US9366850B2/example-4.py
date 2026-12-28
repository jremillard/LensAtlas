"""US9366850B2/example-4: microscope objective, 15 elements, 2 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    12: (-1.0, 4.11668e-08, 8.52212e-11, 7.60013e-14, 3.05264e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.719, 0.7, 1.6935),  # 1
    (3.092, 1.8, 1.84666),
    (-11.276, 1.0, 1.788),
    (10.08, 1.0, None),
    (0.0, 4.2, None),  # 5
    (-6.95, 1.0, 1.6727),
    (20.594, 3.5, 1.43425),
    (-4.811, 1.3, 1.6935),
    (-8.41, 0.2, None),
    (0.0, 3.0, 1.5168),  # 10
    (0.0, 0.06, 1.5569),
    (0.0, 0.0, 10001.0),
    (0.0, 0.06, 1.5276),
    (0.0, 2.5, 1.5168),
    (0.0, 1.2, None),  # 15
    (-38.548, 1.0, 1.72342),
    (38.548, 3.9, 1.49782),
    (-15.833, 0.2, None),
    (80.931, 4.7, 1.49782),
    (-13.735, 1.2, 1.6134),  # 20
    (33.847, 4.6, 1.49782),
    (-29.51, 0.1, None),
    (39.808, 1.2, 1.6134),
    (19.17, 5.9, 1.49782),
    (-45.256, 0.1, None),  # 25
    (20.743, 4.0, 1.56907),
    (0.0, 0.1, None),
    (11.6, 3.2, 1.72916),
    (17.818, 12.18, None),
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
