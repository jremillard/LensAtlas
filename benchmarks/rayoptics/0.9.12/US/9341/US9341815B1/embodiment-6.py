"""US9341815B1/embodiment-6: miniature camera lens, 3 elements, 2.36 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.36 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.276, 0.8, (1.528, 55.7)),  # 1
    (-7.535, 0.064, None),
    (0.0, 0.345, None),  # 3: stop
    (-1.1, 0.532, (1.57, 30.2)),
    (-0.52, 0.035, None),  # 5
    (100.0, 0.3, (1.57, 30.2)),
    (0.634, 0.4, None),
    (0.0, 0.21, (1.511, 64.2)),
    (0.0, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2736, -6.0697e-02, -2.937e-02, 1.1158e-02, -3.1127e-01, 1.6998e-01, 0.0, 0.0),
    2: (-30.888, -1.6673e-01, -4.2436e-01, 4.4085e+00, -1.8216e+01, 2.5523e+01, 0.0, 0.0),
    4: (-16.143, -1.5035e+00, -1.1983e+00, 8.8482e+01, -9.2533e+02, 4.2192e+03, -6.8951e+03, 0.0),
    5: (-3.543, -2.6114e+00, 1.5854e+01, -6.0385e+01, 1.1103e+02, -6.1956e+01, -8.1954e+00, 0.0),
    6: (-90.0, -4.2127e+00, 2.7669e+01, -1.2553e+02, 3.5714e+02, -6.2695e+02, 6.3024e+02, -2.7181e+02),
    7: (-9.5265, -1.2889e+00, 4.3185e+00, -1.1116e+01, 1.8305e+01, -1.8515e+01, 1.0379e+01, -2.4318e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
