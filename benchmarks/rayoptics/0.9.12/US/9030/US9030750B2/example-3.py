"""US9030750B2/example-3: microscope objective, 13 elements, 2 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    18: (0.0, 6.81197e-08, -3.08352e-10, 6.70196e-14, 6.32486e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.0, 3.99, 1.786),  # 1
    (288.713, 0.98, None),
    (-151.126, 4.98, 1.72),
    (2.325, 2.84, None),
    (-3.106, 7.35, 1.72),  # 5
    (85.258, 4.66, 1.62),
    (-7.652, 3.49, None),
    (-253.129, 1.5, 1.618),
    (18.094, 6.04, 1.498),
    (-8.573, 0.97, 1.697),  # 10
    (-20.465, 0.99, None),
    (13.587, 6.72, 1.498),
    (-12.046, 1.03, 1.606),
    (11.489, 3.63, 1.498),
    (-194.205, 0.2, None),  # 15
    (0.0, 1.5, 1.518),
    (0.0, 0.2, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 1.5, 1.518),  # 20
    (0.0, 0.16, None),
    (11.836, 2.63, 1.603),
    (41.641, 0.24, None),
    (5.654, 3.48, 1.603),
    (9.109, 0.22, None),  # 25
    (2.663, 3.39, 1.518),
    (0.0, 0.22, 1.515),
    (0.0, 0.17, 1.522),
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
print(json.dumps(out))
