"""US12461341B2/table-1: wide-angle lens, 8 elements, 6.233 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 6.233 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-160.989, 0.703, (1.59, 67)),  # 1
    (4.433, 1.625, None),
    (29.705, 2.889, (1.95, 16.5)),
    (150.0, 0.695, None),
    (0.0, 2.219, None),  # 5: stop
    (19.512, 2.61, (1.62, 64)),
    (-8.873, 0.057, None),
    (-7244.374, 2.332, (1.5, 82)),
    (-10.391, 0.057, None),
    (-13.854, 0.482, (1.76, 26)),  # 10
    (15.0, 1.186, None),
    (25.0, 3.041, (1.88, 37)),
    (-14.313, 0.057, None),
    (22.693, 3.669, (1.73, 55)),
    (-16.312, 0.057, None),  # 15
    (-42.649, 2.601, (1.8, 26)),
    (12.536, 5.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.494, -4.1e-04, 3.42e-07, 2.62e-07, -5.81e-09),
    7: (-0.00917, -1.5e-04, -3.38e-06, 3.16e-07, -3.99e-09),
    12: (-10.4, -5.83e-05, -1.41e-06, 1.08e-07, -1e-09),
    13: (-0.809, 1.05e-04, -2.05e-06, 7.22e-08, -2.48e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
