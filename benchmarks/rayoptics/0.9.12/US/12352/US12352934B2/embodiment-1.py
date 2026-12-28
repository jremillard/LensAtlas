"""US12352934B2/embodiment-1: infrared lens, 2 elements, 2.69 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.69 / 2.24

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, 0.01, None),  # 1: stop
    (0.91581, 1.22, 1.641),
    (1.12939, 0.237, None),
    (-1.26436, 1.36, 1.641),
    (-0.85917, 0.501, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.18857e-03, -1.34037e-01, 4.53462e-01, -8.30254e-01, 4.73254e-01),
    3: (0.0, 4.57079e-01, -2.22219e+00, 4.8487e+01, -5.00503e+02, 1.83178e+03),
    4: (0.0, -8.38123e-01, -8.05146e+00, 1.11214e+02, -1.22438e+03, 3.84208e+03),
    5: (0.0, 1.90638e-01, -6.48769e-01, 2.80347e+00, -5.4193e+00, 4.76439e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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
