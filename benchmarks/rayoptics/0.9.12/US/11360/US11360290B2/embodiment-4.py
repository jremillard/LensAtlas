"""US11360290B2/embodiment-4: telephoto lens, 3 elements, 3.49 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.49 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.198, None),  # 1: stop
    (0.98, 1.1, (1.641, 19.4)),
    (4.747, 0.049, None),
    (1.143, 0.249, (1.641, 19.4)),
    (0.418, 0.927, None),  # 5
    (-7.042, 0.646, (1.641, 19.4)),
    (-0.998, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.19305, 1.253e-02, 1.5918e-02, 0.0, 0.0),
    3: (-98.972, -4.0462e-02, -4.3006e-02, -6.5113e+00, 8.8257e+00),
    4: (4.1263, -1.6636e+00, -1.8618e+00, -9.1243e+00, -6.6654e+00),
    5: (-0.57793, -9.4061e-01, -1.4384e+00, 4.9643e+00, 0.0),
    6: (-99.0, -7.4709e-02, 1.4448e-01, 0.0, 0.0),
    7: (-0.10783, 8.3248e-03, 4.1756e-02, 2.4996e-02, 0.0),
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
