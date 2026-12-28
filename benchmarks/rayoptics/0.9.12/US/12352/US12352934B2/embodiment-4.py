"""US12352934B2/embodiment-4: infrared lens, 2 elements, 3.14 mm, f/2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 850.0  # nm
OBJECT_DISTANCE = 4000.0
STOP = 1
EPD = 3.14 / 2.62

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.0, 0.035, None),  # 1: stop
    (0.91112, 1.103, 1.683),
    (1.10917, 0.382, None),
    (-0.94479, 1.466, 1.673),
    (-0.92897, 0.548, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -8.24236e-03, -6.53451e-02, 2.64338e-01, -7.07505e-01, 5.9718e-01),
    3: (0.0, 3.96302e-01, -2.45275e+00, 4.90078e+01, -3.56605e+02, 1.00284e+03),
    4: (0.0, -7.8246e-01, -7.73276e+00, 9.36103e+01, -8.8854e+02, 2.4404e+03),
    5: (0.0, 1.21236e-01, -2.61321e-01, 1.30873e+00, -2.53919e+00, 2.12984e+00),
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
