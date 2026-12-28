"""US10634873B2/embodiment-12: infrared lens, 4 elements, 1.03 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.03 / 1.5

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (1.422, 0.846, 1.618),  # 1
    (0.765, 0.222, None),
    (0.0, 0.049, None),  # 3: stop
    (-7.695, 0.56, 1.618),
    (-0.466, 0.135, None),  # 5
    (-0.271, 0.353, 1.634),
    (-0.776, 0.03, None),
    (0.51, 0.759, 1.535),
    (-8.998, 0.535, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.4869, 4.2236e-01, -2.7562e-01, 2.505e-01, 0.0, 0.0, 0.0, 0.0),
    2: (-0.47587, 5.9226e-01, 4.2114e+00, -2.3869e+01, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, -1.4291e+00, 1.4924e+01, -2.7186e+02, 1.1921e+03, 0.0, 0.0, 0.0),
    5: (-0.74153, 1.6574e+00, -1.1222e+01, 4.5152e+01, -7.4246e+01, -1.0727e+02, 3.4937e+02, 0.0),
    6: (-2.5394, 4.5493e-01, -1.7076e+01, 1.0074e+02, -2.4822e+02, 3.0275e+02, -1.5186e+02, 0.0),
    7: (-0.45848, -2.231e-01, 5.2812e-01, -1.0538e+01, 4.2676e+01, -6.4731e+01, 3.6523e+01, 0.0),
    8: (-5.3201, 5.9458e-01, -2.3503e+00, 3.6851e+00, -2.6567e+00, 7.2622e-01, 0.0, 0.0),
    9: (35.645, 6.105e-01, -1.1581e+00, -2.1566e+00, 9.2076e+00, -1.1452e+01, 6.2329e+00, -1.2626e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
