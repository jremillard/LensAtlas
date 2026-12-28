"""US9030750B2/example-2: microscope objective, 13 elements, 2 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    17: (0.0, 4.74734e-08, -2.5771e-10, 1.55521e-13, 4.49132e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.232, 3.99, 1.786),  # 1
    (-60.987, 4.98, 1.713),
    (2.308, 2.86, None),
    (-3.041, 7.36, 1.729),
    (61.353, 4.68, 1.603),  # 5
    (-7.487, 3.5, None),
    (-231.449, 1.5, 1.624),
    (18.386, 6.05, 1.498),
    (-8.505, 0.98, 1.697),
    (-19.71, 1.0, None),  # 10
    (13.511, 6.72, 1.498),
    (-12.55, 1.03, 1.613),
    (11.434, 3.62, 1.498),
    (-95.573, 0.2, None),
    (0.0, 1.5, 1.518),  # 15
    (0.0, 0.2, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 1.5, 1.518),
    (0.0, 0.15, None),  # 20
    (11.264, 2.62, 1.498),
    (45.586, 0.22, None),
    (5.64, 3.46, 1.603),
    (9.283, 0.19, None),
    (2.63, 3.41, 1.518),  # 25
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
