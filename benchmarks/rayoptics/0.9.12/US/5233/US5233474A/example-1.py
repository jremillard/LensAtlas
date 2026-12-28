"""US5233474A/example-1: camera lens, 5 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.8

ASPHERES = {  # surface: conic constant, A4
    8: (0.0, -7.926e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1351, 10.43, (1.58913, 61.2)),  # 1
    (-1509.94, 0.35, None),
    (225.4, 8.34, (1.62041, 60.3)),
    (49.74, 69.55, None),
    (84.27, 38.23, (1.7725, 49.6)),  # 5
    (-169.98, 3.571, None),
    (0.0, 14.509, None),  # 7: stop
    (-84.6, 6.95, (1.7847, 26.2)),
    (124.89, 2.29, None),
    (686.55, 11.14, (1.7725, 49.6)),  # 10
    (-64.47, 127.2, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
