"""US9880396B2/embodiment-6: miniature camera lens, 6 elements, 2.385 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.385 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.26678, 1.505872, (1.565, 58)),  # 1
    (5.32758, 2.619963, None),
    (25.54656, 1.320703, (1.565, 58)),
    (3.2825, 2.059108, None),
    (7.35681, 8.663506, (1.65, 21.4)),  # 5
    (9.55272, 0.501613, None),
    (0.0, 0.312658, None),  # 7: stop
    (29.79553, 1.277536, (1.565, 58)),
    (-4.87874, 0.898407, None),
    (6.3911, 6.204709, (1.565, 58)),  # 10
    (-4.22352, 0.182002, None),
    (-3.61948, 1.491041, (1.65, 21.4)),
    (-6.88343, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.612883, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.43783, 1.73036e-06, -2.02025e-08, -1.72149e-10, 5.85979e-14),
    2: (-0.333865, -1.09851e-03, 6.52802e-06, 4.69846e-08, -2.38223e-09),
    3: (13.0911, 1.82361e-04, 1.15653e-07, -7.88822e-08, 2.18248e-09),
    4: (-0.45962, 3.09985e-04, -8.35597e-07, -2.57337e-06, -5.54646e-08),
    5: (-1.06663, -9.89965e-05, 1.55519e-05, -1.64645e-06, -1.02057e-09),
    6: (10.681, 4.45843e-03, -2.18531e-04, 6.28416e-05, -9.38923e-06),
    8: (50.0, 4.7737e-03, -1.68577e-04, -6.98609e-05, 5.67174e-06),
    9: (-0.084301, 5.21698e-04, -2.6495e-04, -9.75114e-06, -2.69184e-06),
    10: (-0.315162, -1.96374e-04, -1.58139e-04, 1.10971e-05, -1.02464e-06),
    11: (-0.0016, -7.29324e-04, 4.41141e-05, 6.77176e-06, 3.50567e-07),
    12: (-0.135184, 3.53587e-04, 5.43177e-05, 8.02835e-06, 9.25742e-07),
    13: (-10.3671, 1.36795e-03, 1.79739e-05, -2.19567e-06, 3.59899e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
