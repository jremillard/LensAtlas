"""US9759892B2/embodiment-8: wide-angle lens, 5 elements, 2.77 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.77 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.665, 0.92, (1.691, 54.7)),  # 1
    (2.621, 2.58, None),
    (-4.28, 3.2, (1.564, 36.4)),
    (-2.447, 0.876, None),
    (-13.445, 0.754, (1.55, 42.4)),  # 5
    (-11.539, 0.081, None),
    (0.0, 0.961, None),  # 7: stop
    (8.935, 3.0, (1.544, 55.9)),
    (-1.595, 2.483, (1.661, 20.4)),
    (-4.601, 1.0, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.345, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.9067, -7.6119e-03, 3.8865e-04, 5.0878e-05, -6.2972e-06),
    4: (-3.8612, -4.7067e-03, 6.91e-04, -4.1142e-05, 1.4761e-06),
    5: (-1.0, 3.2822e-02, -1.1376e-02, 2.5716e-03, -3.704e-04),
    6: (-1.0, -3.6424e-03, -3.7993e-03, 9.3628e-04, -1.6201e-04),
    8: (-15.804, -7.7643e-03, -3.0492e-04, 4.2796e-05, -2.5766e-05),
    9: (-0.71928, -1.0359e-02, 2.3742e-03, -8.2397e-04, 2.3848e-04),
    10: (-0.37607, 7.0949e-05, 1.4689e-04, -7.8029e-06, 1.034e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9}  # number: front surface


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
