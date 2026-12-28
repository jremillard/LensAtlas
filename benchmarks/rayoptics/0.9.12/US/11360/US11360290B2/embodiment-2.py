"""US11360290B2/embodiment-2: infrared lens, 3 elements, 3.5 mm, f/2.87. RayOptics 0.9.12.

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
    (0.0, -0.213, None),  # 1: stop
    (0.835, 1.1, 1.536),
    (-191.902, 0.099, None),
    (2.233, 0.235, 1.641),
    (0.41, 0.728, None),  # 5
    (-70.929, 0.682, 1.535),
    (-0.824, 0.446, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.16115, 4.3466e-03, 1.2356e-02, 0.0),
    3: (-44.051, 1.1178e-01, -2.4026e-01, -4.6191e+00),
    4: (17.967, -2.3657e+00, 7.8056e-01, -1.2957e+01),
    5: (-0.95644, -1.6325e+00, 5.125e+00, 0.0),
    6: (-79.201, -7.9869e-02, -7.281e-02, 0.0),
    7: (-0.2103, 1.4107e-02, 1.0737e-02, -1.9248e-02),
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
