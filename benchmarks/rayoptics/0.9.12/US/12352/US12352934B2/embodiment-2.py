"""US12352934B2/embodiment-2: infrared lens, 2 elements, 1.5 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
OBJECT_DISTANCE = 5000.0
STOP = 1
EPD = 1.5 / 2.15

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, 0.01, None),  # 1: stop
    (0.53388, 0.699, 1.634),
    (0.6842, 0.169, None),
    (-0.8463, 0.721, 1.634),
    (-0.50536, 0.252, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.28174e-02, -7.45498e-01, -7.62894e+00, 1.19339e+02, -4.85982e+02),
    3: (0.0, 3.20884e+00, -7.21354e+01, 2.84983e+03, -6.01165e+04, 5.35239e+05),
    4: (0.0, -2.63167e+00, -2.47388e+02, 1.03875e+04, -2.5032e+05, 1.985e+06),
    5: (0.0, 7.46907e-01, -1.64895e+01, 2.28584e+02, -1.44039e+03, 3.63308e+03),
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
