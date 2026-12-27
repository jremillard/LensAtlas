"""US12271053B2/embodiment-5: wide-angle lens, 4 elements, 2.52 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.52 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-45.52, 0.6, (1.593, 60.6)),  # 1
    (1.8059, 1.638, None),
    (3.049, 1.595, (1.612, 58.2)),
    (-3.9845, -0.1, None),
    (0.0, 0.825, None),  # 5: stop
    (-3.2105, 1.656, (1.535, 56)),
    (-1.2844, 0.05, None),
    (3.8784, 0.5, (1.616, 23.5)),
    (1.7422, 2.0, None),
    (0.0, 0.7, (1.508, 64.2)),  # 10
    (0.0, 0.537, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (1.35474, -2.52290192e-02, -2.39134656e-02, 1.14670128e-02, -8.04972352e-03, 2.81455615e-03),
    7: (-2.06043, -3.63384084e-03, -1.83922513e-02, 6.52269308e-03, -1.42004621e-03, 1.88847181e-04),
    8: (-67.5013, -6.24629234e-03, 1.83490633e-04, 1.54746317e-03, -2.65114771e-04, 1.1494993e-05),
    9: (-10.9837, -2.79000409e-02, 1.2868396e-02, -3.26165268e-03, 6.37467961e-04, -5.09756469e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
