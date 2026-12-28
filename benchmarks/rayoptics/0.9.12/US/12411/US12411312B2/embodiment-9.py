"""US12411312B2/embodiment-9: infrared lens, 2 elements, 0.43 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.43 / 1.3

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, 0.017, None),  # 1: stop
    (-100.0, 0.274, 1.634),
    (-0.2512, -0.022, None),
    (0.0, 0.096, None),
    (-0.2333, 0.221, 1.634),  # 5
    (-0.2434, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (90.0, 4.94709e+01, -1.10285e+04, 1.09481e+06, -6.22239e+07, 2.012e+09, -3.45243e+10, 2.44784e+11, 0.0),
    3: (-1.26277, 1.38498e+01, -1.17097e+03, 5.03162e+04, -1.21143e+06, 1.55011e+07, -7.80713e+07, 0.0, 0.0),
    5: (-2.1965, -6.65608e+00, 3.16069e+02, -9.18702e+03, 2.80506e+05, -3.7781e+06, 2.12519e+07, -3.76148e+07, 0.0),
    6: (-3.67531, -1.43492e+01, -3.40836e+02, 3.9572e+04, -1.44942e+06, 2.87179e+07, -3.22429e+08, 1.931e+09, -4.77191e+09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
