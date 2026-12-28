"""US11360290B2/embodiment-6: infrared lens, 3 elements, 3.5 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.5 / 2.87

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, -0.221, None),  # 1: stop
    (0.815, 1.092, 1.536),
    (2.516, 0.124, None),
    (1.682, 0.235, 1.617),
    (0.428, 0.798, None),  # 5
    (-42.822, 0.514, 1.535),
    (-0.807, 0.527, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.16648, 1.7586e-03, 1.0849e-02, 0.0),
    3: (0.0, -4.9728e-01, 1.3688e+00, -1.0073e+01),
    4: (0.0, -3.2199e+00, 2.1591e+00, -1.4118e+01),
    5: (-1.0793, -1.9043e+00, 7.2378e+00, 0.0),
    6: (0.0, -5.0898e-02, -5.7403e-02, 0.0),
    7: (-0.1634, 3.177e-02, 1.9628e-02, 1.8346e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
