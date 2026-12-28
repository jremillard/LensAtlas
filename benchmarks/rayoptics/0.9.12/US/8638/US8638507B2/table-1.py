"""US8638507B2/table-1: fisheye lens, 8 elements, 1.68 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.68 / 1.55

ASPHERES = {  # surface: conic constant, A4
    15: (0.0437, -0.0031),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.9444, 1.0, (1.743299, 49.22)),  # 1
    (4.75, 2.812, None),
    (289.0614, 0.8, (1.744001, 44.899)),
    (4.8652, 1.4782, None),
    (-18.2821, 0.8, (1.677902, 55.518)),  # 5
    (7.7897, 1.8876, None),
    (23.7713, 1.4, (1.805184, 25.046)),
    (-10.5745, 5.5064, None),
    (0.0, 0.1, None),  # 9: stop
    (7.9602, 1.5, (1.487489, 70.44)),  # 10
    (-14.8669, 0.7928, None),
    (22.3286, 2.2, (1.620409, 60.34)),
    (-3.6, 0.7, (1.755199, 27.53)),
    (-189.1332, 0.7378, None),
    (12.3953, 1.8, (1.48463, 69.8)),  # 15
    (-5.1469, 0.1, None),
    (0.0, 2.25, (1.516798, 64.198)),
    (0.0, 3.1681, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
