"""US11650397B2/table-1: camera lens, 7 elements, 14.257 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 14.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.772, 2.5, (1.7725, 49.62)),  # 1
    (13.56, 9.131, None),
    (-25.204, 6.049, (1.8348, 42.72)),
    (-35.65, 15.173, None),
    (62.362, 4.599, (1.8042, 46.5)),  # 5
    (-62.362, 6.918, None),
    (0.0, 4.0, None),  # 7: stop
    (19.35, 6.496, (1.4971, 81.56)),
    (-34.344, 3.768, None),
    (-90.178, 2.55, (1.8081, 22.76)),  # 10
    (18.264, 4.535, None),
    (26.083, 7.204, (1.5928, 68.62)),
    (-31.09, 8.682, None),
    (-45.976, 3.05, (1.7555, 45.59)),
    (-120.0, 0.5, None),  # 15
    (0.0, 1.1, (1.5168, 64.17)),
    (0.0, 0.5, None),
    (0.0, 1.1, (1.5168, 64.17)),
    (0.0, 3.388, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.77205, 5.294e-06, 3.4185e-08, 0.0, 0.0),
    9: (-3.466, 2.7021e-05, -3.4495e-08, 0.0, 0.0),
    15: (0.0, -7.9572e-05, -2.2783e-07, -9.8448e-10, 1.3392e-11),
    16: (0.0, -7.5011e-05, -3.6238e-07, 1.9905e-09, 5.4521e-13),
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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
