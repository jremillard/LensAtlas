"""US8711492B2/embodiment-4: wide-angle lens, 6 elements, 3.36 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.36 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.958, 1.663, (1.72, 50.4)),  # 1
    (2.5, 1.33, None),
    (11.151, 3.6, (1.805, 25.4)),
    (1200.48, 0.054, None),
    (0.0, 0.327, None),  # 5: stop
    (-7.415, 1.716, (1.516, 64.1)),
    (-3.514, 0.1, None),
    (24.809, 3.458, (1.729, 54.7)),
    (-7.01, 0.07, None),
    (13201.975, 0.6, (1.847, 23.8)),  # 10
    (5.5, 0.01, None),
    (5.5, 2.871, (1.729, 54.7)),
    (-17.702, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 3.342, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (18.05, -2.2784e-03, -1.675e-04, 1.6319e-05, -3.4708e-06),
    9: (1.6354, -3.1197e-04, -4.6504e-06, -1.5713e-06, -4.0133e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
