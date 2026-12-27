"""US11480757B2/embodiment-1: telephoto lens, 3 elements, 28.23 mm, f/3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.23 / 3.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.541, 1.709, (1.584, 28.2)),  # 1
    (15.975, 0.06, None),
    (8.887, 0.553, (1.65, 21.5)),
    (3.741, 1.326, None),
    (14.695, 0.9, (1.81, 40.9)),  # 5
    (193.424, 0.03, None),
    (0.0, 5.0, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.835, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0627, -1.3161e-04, 1.5293e-07, -4.8187e-06, 4.6481e-07, -3.0004e-08, 1.5948e-09, -4.1036e-11),
    2: (-20.057, -4.5068e-03, 1.436e-03, -2.5597e-04, 2.549e-05, -1.4345e-06, 4.2849e-08, -5.3363e-10),
    3: (0.07856, -4.1303e-03, 1.0869e-03, -1.9981e-04, 2.0669e-05, -1.1879e-06, 3.4707e-08, -3.8851e-10),
    4: (-0.040977, -2.4875e-04, -2.8403e-04, -1.0592e-04, 2.9615e-05, -3.5437e-06, 2.0393e-07, -4.8103e-09),
    5: (-1.278, 1.7967e-03, -1.1273e-04, -9.5972e-05, 2.1512e-05, -2.1464e-06, 1.0941e-07, -2.2889e-09),
    6: (-99.0, 1.0398e-03, -1.5121e-04, -4.5258e-05, 1.1965e-05, -1.2727e-06, 6.8595e-08, -1.5191e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
