"""US10816779B2/embodiment-2: miniature camera lens, 4 elements, 0.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1000.0, 0.2, (1.62, 60.5)),  # 1
    (0.4559, 0.5052, None),
    (0.6893, 0.5725, (1.73, 29)),
    (5.1063, 0.3061, None),
    (0.0, 0.03, None),  # 5: stop
    (0.0, 0.2364, (1.73, 29)),
    (-7.4217, 0.058, None),
    (9.1663, 0.5788, (1.62, 60.5)),
    (-0.7493, 0.2366, None),
    (0.0, 0.21, (1.52, 64.2)),  # 10
    (0.0, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.0, 2.8743e-02, -5.6735e-03, 1.0365e-03, -5.8854e-05),
    2: (-0.8666, -7.6936e-01, 3.4368e-01, -2.5167e-01, 3.1893e-02),
    3: (-0.8775, -2.3508e-01, -5.3032e-01, 4.9436e-01, -1.3742e-01),
    4: (-2.1101, -2.0343e-01, 3.4725e-01, -4.0023e-01, 1.6882e-01),
    7: (-0.000000000000009946, -8.9376e-01, 1.4936e+01, -6.5435e+01, 9.5592e+01),
    8: (0.000000000000001299, -1.5897e+00, 8.4218e+00, -1.385e+01, -1.7874e+00),
    9: (0.1081, 2.3742e-01, 5.5112e-01, -3.8162e+00, 8.191e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
