"""US11953654B2/embodiment-5: miniature camera lens, 4 elements, 2.57 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.57 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.125, None),  # 1: stop
    (1.08, 0.355, (1.544, 56)),
    (4.301, 0.121, None),
    (0.0, 0.185, None),
    (-1.646, 0.22, (1.66, 20.4)),  # 5
    (-2.287, 0.348, None),
    (-2.877, 0.4, (1.544, 56)),
    (-0.747, 0.192, None),
    (6.804, 0.3, (1.544, 56)),
    (0.72, 0.5, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.83779, 6.4438e-02, -3.2503e-01, 1.5519e+00, -4.8776e+00, 0.0, 0.0, 0.0),
    3: (-90.0, -7.2116e-03, -1.0667e+00, 1.4672e+00, -4.0314e+00, 0.0, 0.0, 0.0),
    5: (5.0821, -4.0461e-01, 1.1439e+00, -9.4649e+00, 4.299e+01, -4.7987e+01, 0.0, 0.0),
    6: (-3.2601, -2.3103e-01, -3.2333e-01, 3.7328e+00, -1.3783e+01, 3.9818e+01, -3.6232e+01, 0.0),
    7: (1.9266, 4.3412e-01, -1.6621e-01, -1.0939e+00, 1.7202e+00, -9.9177e-01, 2.0674e-01, -6.3497e-02),
    8: (-5.0378, 1.1497e-01, 1.0032e+00, -2.7614e+00, 3.1125e+00, -1.8077e+00, 5.3316e-01, 5.826e-04),
    9: (-40.503, 8.2918e-03, -3.6237e-01, 4.3661e-01, -2.3241e-01, 6.5659e-02, -9.649e-03, 0.0),
    10: (-5.873, -1.4808e-01, 4.9505e-02, -1.2317e-02, 1.2915e-03, 8.0173e-04, -3.3966e-04, 3.6891e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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
