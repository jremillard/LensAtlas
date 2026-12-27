"""US9442268B2/embodiment-8: miniature camera lens, 3 elements, 0.84 mm, f/2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.84 / 2.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (0.432, 0.244, (1.544, 55.9)),
    (100.0, 0.101, None),
    (-0.318, 0.15, (1.634, 23.8)),
    (-0.391, 0.096, None),  # 5
    (0.456, 0.197, (1.544, 55.9)),
    (0.375, 0.1, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.126, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.4186, 2.1017e+00, 1.024e+03, -1.1031e+05, 6.2276e+06, -1.9754e+08, 3.2904e+09, -2.2367e+10),
    3: (90.0, -9.568e+00, 3.6213e+02, -2.6607e+04, 7.4027e+05, -8.632e+06, -4.283e+06, 6.0169e+08),
    4: (-2.8644, -3.1999e+01, 1.0333e+03, -5.9902e+04, 2.1019e+06, -3.2511e+07, 1.5985e+08, 3.8813e+08),
    5: (-0.17432, -1.426e+01, 9.2802e+01, 1.3567e+04, -5.5755e+05, 1.1294e+07, -1.0746e+08, 3.8363e+08),
    6: (-8.8347, -1.6128e+01, 2.2278e+02, -1.9468e+03, 1.1809e+04, -4.7107e+04, 1.0883e+05, -1.0856e+05),
    7: (-2.0752, -1.4144e+01, 1.4449e+02, -1.0659e+03, 5.2195e+03, -1.5814e+04, 2.6424e+04, -1.8475e+04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
