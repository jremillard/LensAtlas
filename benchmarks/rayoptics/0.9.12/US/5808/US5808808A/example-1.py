"""US5808808A/example-1: wide-angle lens, 5 elements, 16.085 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 16.085 / 2.87

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 3.0558e-05, -6.9483e-08, 4.7957e-11, -1.9606e-15),
    2: (0.0, 5.1365e-05, 2.0701e-08, 2.7987e-10, -8.3838e-13),
    8: (0.0, 6.4243e-05, -1.3275e-06, 6.7514e-08, -1.4021e-09),
    10: (0.0, 5.6429e-05, 4.3681e-07, -1.2163e-09, 2.02e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.047, 3.873, (1.6968, 55.53)),  # 1
    (14.3899, 12.46, None),
    (108.0948, 3.538, (1.84666, 23.78)),
    (-653.5641, 16.87, None),
    (0.0, 0.015, None),  # 5: stop
    (12.605, 1.0, (1.80518, 25.43)),
    (7.5285, 7.877, (1.6968, 55.53)),
    (-63.6768, 10.366, None),
    (-7.9374, 2.0, (1.6223, 53.2)),
    (-13.4209, 7.0151, None),  # 10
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
