"""US10268020B2/embodiment-3: camera lens, 5 elements, 3.498 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.498 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (105.9347697, 17.76, (1.517, 64.2)),  # 1
    (8.954577676, 4.124, None),
    (-51.37081776, 1.497, (1.497, 81.61)),
    (6.298648331, 10.955, None),
    (9.750645536, 6.643, (1.565, 58)),  # 5
    (-12.03407742, -0.336, None),
    (0.0, 1.465, None),  # 7: stop
    (6.963791769, 2.544, (1.497, 81.61)),
    (-7.745456258, 0.059, None),
    (-16.99592341, 0.875, (1.661, 20.4)),  # 10
    (11.44332153, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 5.021, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.278673, -1.872399e-04, -5.297212e-06, -4.020599e-07, 1.384875e-08),
    6: (2.526516, 1.095907e-04, -2.400002e-07, 3.962028e-07, 1.978191e-08),
    10: (-40.68333, -1.471334e-03, -1.082003e-05, -2.957723e-07, -3.201394e-08),
    11: (8.012238, 8.278217e-04, -1.050636e-04, 8.047023e-06, -6.068622e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
