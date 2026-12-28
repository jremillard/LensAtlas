"""US8081391B1/table-1: projection lens, 8 elements, 19.28 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 19.28 / 2

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-1762.0037, 0.0, 1.3719124e-05, 2.4610669e-05, -4.1057965e-06, 3.0940196e-07, -1.0868151e-08, 1.0507902e-10, 2.1134006e-12),
    2: (-10512.48, 0.0, 0.00016303474, -1.3420518e-05, 1.0043368e-06, -1.0977478e-07, 1.1220476e-08, -6.0191177e-10, 1.2789507e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-505.465, 3.3, (1.491, 57.6)),  # 1
    (228.339, 6.0, None),
    (-360.055, 1.5, (1.48749, 70.5)),
    (17.19, 26.25, None),
    (41.315, 2.69, (1.7725, 49.6)),  # 5
    (-159.515, 11.4, None),
    (0.0, 14.98, None),  # 7: stop
    (6819.474, 2.87, (1.713, 53.9)),
    (-35.618, 2.09, None),
    (-24.429, 1.0, (1.76182, 26.6)),  # 10
    (50.961, 1.74, None),
    (-80.651, 4.06, (1.713, 53.9)),
    (-38.386, 0.2, None),
    (53.722, 5.1, (1.60311, 60.6)),
    (-51.07, 1.4, None),  # 15
    (40.284, 5.98, (1.60311, 60.6)),
    (0.0, 9.4, None),
    (0.0, 26.0, (1.51633, 64.1)),
    (0.0, 0.0131, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
