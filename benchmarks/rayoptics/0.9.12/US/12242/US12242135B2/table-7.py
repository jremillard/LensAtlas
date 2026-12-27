"""US12242135B2/table-7: camera lens, 6 elements, 10.457 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 10.457 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-73.506, 1.0, (1.777, 49.6)),  # 1
    (17.566, 2.455, None),
    (-7.097, 2.599, (1.748, 44.9)),
    (-7.661, 2.36, None),
    (0.0, 0.959, None),  # 5: stop
    (26.611, 2.865, (1.725, 50.5)),
    (-13.63, 0.13, None),
    (13.0, 4.095, (1.701, 55)),
    (-15.026, 0.5, (1.779, 24.7)),
    (10.45, 1.845, None),  # 10
    (-17.178, 2.364, (1.758, 52.4)),
    (-11.803, 2.722, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 5.256, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.00783667, -2.90564e-04, 2.16128e-05, 2.54554e-07, -1.10355e-08),
    4: (-0.130191, 2.3595e-04, 8.82309e-06, 1.65942e-07, -5.04862e-09),
    11: (7.89275, 9.08003e-04, 9.36894e-06, -4.42549e-08, -2.56948e-09),
    12: (2.96276, 9.33734e-04, 1.23129e-05, 1.69766e-07, 7.21125e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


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
