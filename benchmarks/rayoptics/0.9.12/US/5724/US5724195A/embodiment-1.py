"""US5724195A/embodiment-1: wide-angle lens, 8 elements, 2.88 mm, f/0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 2.88 / 0.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    14: (0.0, -3.886e-05, -7.6296e-07, 4.8918e-09, -9.4415e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.431, 1.5, (1.7725, 49.6)),  # 1
    (12.48, 13.92, None),
    (49.884, 1.22, (1.83481, 42.7)),
    (7.548, 2.23, None),
    (-25.288, 1.2, (1.80023, 29.2)),  # 5
    (7.403, 4.65, (1.84666, 23.8)),
    (-15.916, 5.94, None),
    (0.0, 4.87, None),  # 8: stop
    (55.036, 3.84, (1.7432, 49.3)),
    (-29.471, 2.11, None),  # 10
    (-506.763, 1.2, (1.84666, 23.8)),
    (8.976, 7.0, (1.764, 49)),
    (-31.908, 0.96, None),
    (11.969, 5.7, (1.66625, 55.2)),
    (-46.478, 3.7, None),  # 15
    (0.0, 5.7, (1.49782, 66.8)),
    (0.0, 0.0029, None),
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
