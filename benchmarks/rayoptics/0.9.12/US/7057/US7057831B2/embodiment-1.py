"""US7057831B2/embodiment-1: telephoto lens, 16 elements, 391.93 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 391.93 / 4.12

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-2.717293, -6.524983e-09, -6.404411e-13, 6.251491e-17, 1.220879e-19),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (122.617, 9.71, (1.86723, 42.2)),  # 1
    (661.755, 0.2, (1.57159, 13.5)),
    (406.479, 6.11, (1.487, 70.4)),
    (-661.862, 0.15, None),
    (79.912, 10.07, (1.487, 70.4)),  # 5
    (249.946, 5.36, None),
    (-3949.515, 4.0, (1.86922, 30.5)),
    (111.753, 0.15, None),
    (62.093, 10.24, (1.487, 70.4)),
    (226.601, 3.77, None),  # 10
    (52.863, 5.3, (1.88015, 37.1)),
    (37.793, 22.65, None),
    (219.518, 1.8, (1.43384, 95.1)),
    (73.014, 27.79, None),
    (0.0, 12.76, None),  # 15: stop
    (91.128, 1.3, (1.85, 23)),
    (28.601, 4.87, (1.56522, 42.2)),
    (-374.421, 0.3, None),
    (74.227, 4.34, (1.80488, 24.2)),
    (-53.74, 1.3, (1.885, 41)),  # 20
    (37.108, 3.12, None),
    (-85.901, 1.3, (1.85887, 42.7)),
    (115.41, 1.6, None),
    (85.205, 5.77, (1.68713, 29.3)),
    (-31.635, 1.4, (1.885, 41)),  # 25
    (-168.381, 20.24, None),
    (108.004, 6.92, (1.502, 61.5)),
    (-72.792, 1.0, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 62.3311, None),  # 30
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
