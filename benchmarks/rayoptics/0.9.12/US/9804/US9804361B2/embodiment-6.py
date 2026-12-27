"""US9804361B2/embodiment-6: miniature camera lens, 4 elements, 1.535 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 7
EPD = 1.535 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.30143084, 0.8, (1.786, 44.2)),  # 1
    (2.651835012, 3.726, None),
    (-3.721671685, 2.491, (1.632, 23.42)),
    (-2.272, 0.183, None),
    (-4.250074919, 0.85, (1.531, 56.04)),  # 5
    (-4.058905193, 1.382, None),
    (0.0, 2.096, None),  # 7: stop
    (4.996275327, 2.072, (1.531, 56.04)),
    (-3.302412569, 0.05, None),
    (0.0, 0.85, (1.517, 64.13)),  # 10
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.1775775, 1.416711e-03, -1.829725e-03, 3.991219e-04, -2.294006e-05, 9.315624e-08, -1e-14),
    4: (-1.030373, 1.145144e-02, -1.644609e-03, 1.87502e-04, -8.921764e-06, -2.888215e-08, -2e-14),
    5: (-273147.5, -1.568319e-02, 7.408148e-03, -5.548433e-04, -5.128645e-06, -2.4016e-10, 0.0),
    6: (-213011.1, -4.237859e-02, 1.587926e-02, -2.464646e-03, 1.380411e-04, -3.427e-11, 0.0),
    8: (-4.56231, 7.262222e-04, 6.437213e-04, -2.975514e-04, 4.738674e-06, -3.663e-11, -2e-14),
    9: (-11.95501, -1.993611e-02, 6.984479e-03, -1.158393e-03, 5.907533e-05, -1.574e-11, -2e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8}  # number: front surface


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
