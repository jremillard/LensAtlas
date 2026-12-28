"""US11360290B2/embodiment-3: infrared lens, 3 elements, 3.49 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.49 / 2.91

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, -0.219, None),  # 1: stop
    (0.832, 1.1, 1.536),
    (12.122, 0.078, None),
    (1.826, 0.235, 1.634),
    (0.425, 0.803, None),  # 5
    (-8.118, 0.65, 1.634),
    (-0.94, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.14363, 1.6236e-03, 1.0931e-02, 0.0),
    3: (-99.0, -1.0885e-03, 2.5879e-01, -8.1284e+00),
    4: (11.524, -2.2956e+00, 2.3824e-01, -1.6394e+01),
    5: (-0.84375, -1.5125e+00, 3.2494e+00, 0.0),
    6: (-99.0, -5.9733e-02, 7.0589e-02, 0.0),
    7: (-0.23646, -5.0579e-03, 2.2086e-02, -9.4838e-03),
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
