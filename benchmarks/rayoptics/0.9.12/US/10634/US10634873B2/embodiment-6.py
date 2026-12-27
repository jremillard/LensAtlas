"""US10634873B2/embodiment-6: miniature camera lens, 4 elements, 1.84 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 1000.0
STOP = 3
EPD = 1.84 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.972, 0.344, (1.536, 56.1)),  # 1
    (1.295, 0.137, None),
    (0.0, 0.122, None),  # 3: stop
    (-4.092, 0.745, (1.535, 56)),
    (-0.948, 0.236, None),  # 5
    (-0.313, 0.37, (1.535, 56)),
    (-0.692, 0.03, None),
    (0.715, 0.969, (1.535, 56)),
    (2.82, 0.5, None),
    (0.0, 0.21, (1.508, 64.2)),  # 10
    (0.0, 0.127, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.61836, 1.3739e-01, 2.0678e-02, 9.13e-01, 0.0, 0.0, 0.0),
    2: (4.0166, -2.8248e-02, 1.045e+00, -8.5701e+00, 0.0, 0.0, 0.0),
    4: (-9.7783, -3.9856e-01, -3.6645e+00, 2.6609e+01, -1.3357e+02, 0.0, 0.0),
    5: (0.047583, 9.209e-02, -1.2572e+00, -6.4258e-01, 1.4704e+01, -2.9577e+01, 1.9416e+01),
    6: (-1.8931, 4.3852e-01, -9.1531e+00, 3.4314e+01, -5.1998e+01, 3.7372e+01, -1.0742e+01),
    7: (-1.0086, 3.1018e-01, -2.1623e+00, 5.1394e+00, -4.9759e+00, 1.8651e+00, 0.0),
    8: (-3.9034, -1.0149e-01, 1.5353e-01, -1.3382e-01, 6.1681e-02, -1.4948e-02, 0.0),
    9: (-0.84049, -5.0401e-02, -1.205e-01, 1.9224e-01, -1.3516e-01, 4.1994e-02, -5.0119e-03),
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
