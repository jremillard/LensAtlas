"""US12411312B2/embodiment-8: infrared lens, 2 elements, 0.44 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.44 / 1.3

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, 0.018, None),  # 1: stop
    (1.0307, 0.307, 1.634),
    (-0.2496, -0.073, None),
    (0.0, 0.137, None),
    (-0.1692, 0.18, 1.634),  # 5
    (-0.209, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.18827, -3.0645e+01, 3.44554e+03, -2.59503e+05, 1.02321e+07, -2.09251e+08, 1.73138e+09, 0.0, 0.0, 0.0),
    3: (-1.1707, 4.74753e+00, -2.37851e+02, 3.91101e+03, -2.08278e+04, 3.60129e+04, -9.89319e+04, 0.0, 0.0, 0.0),
    5: (-1.96134, -1.4342e+01, 4.72978e+02, -1.75442e+04, 7.85398e+05, -1.77905e+07, 2.16179e+08, -1.39017e+09, 3.75209e+09, 0.0),
    6: (-7.39813, -6.8408e+01, 3.259e+03, -1.18639e+05, 3.16802e+06, -5.93494e+07, 7.63835e+08, -6.40382e+09, 3.12812e+10, -6.70174e+10),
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
