"""US9857565B2/embodiment-6: camera lens, 7 elements, 3.743 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.743 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.90606989, 1.166, (1.723, 37.99)),  # 1
    (5.973933923, 4.39, None),
    (-15.8193348, 1.324, (1.487, 70.44)),
    (5.709377272, 2.193, None),
    (11.27962849, 9.104, (1.806, 33.27)),  # 5
    (-9.735919902, -0.436, None),
    (0.0, 0.486, None),  # 7: stop
    (9.475255149, 4.617, (1.565, 58)),
    (-5.590309202, 0.05, None),
    (-9.993664538, 0.652, (2.003, 19.32)),  # 10
    (8.995075177, 1.722, None),
    (26.0920536, 2.825, (1.497, 81.61)),
    (-9.253197006, 0.283, None),
    (9.369000324, 3.151, (1.954, 32.32)),
    (14.15308998, 1.2, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.978, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-23.56112, 2.712847e-03, -3.634951e-04, 2.57621e-05, -1.194274e-06),
    9: (-1.305624, -5.714542e-05, -5.616452e-05, 6.06468e-07, -7.390165e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
