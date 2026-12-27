"""US9684150B2/embodiment-4: miniature camera lens, 5 elements, 2.214 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.214 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.319856157, 0.392, (1.535, 56.07)),
    (97.27161829, 0.056, None),
    (0.0, 0.0, None),
    (2.08181587, 0.182, (1.642, 22.46)),  # 5
    (1.084738902, 0.169, None),
    (2.148374593, 0.272, (1.535, 56.07)),
    (5.207834769, 0.245, None),
    (-1.727207623, 0.362, (1.535, 56.07)),
    (-0.512074191, 0.03, None),  # 10
    (2.756895155, 0.325, (1.544, 55.53)),
    (0.526918867, 0.184, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.873074, 4.182642e-01, -9.007302e-01, 6.562469e-01, 4.776581e+00, -3.194586e+01, 8.94278e+01, -1.336829e+02, 3.643671e+01, 8.184834e+01),
    3: (1128.56, -9.955889e-01, 5.524404e+00, -1.242678e+01, -3.665508e+01, 2.557769e+02, -5.249939e+02, 3.812455e+02, 0.0, 0.0),
    5: (-80.69214, -7.861613e-01, 4.416204e+00, -5.660714e+00, -5.05444e+01, 2.313746e+02, -3.87761e+02, 2.311124e+02, 0.0, 0.0),
    6: (-13.66661, -1.720934e-01, 2.068884e+00, -5.926265e+00, 7.743336e+00, -2.018253e+01, 6.045431e+01, -6.836498e+01, 0.0, 0.0),
    7: (-54.242, -6.057671e-03, 0.0, -4.244115e+00, 5.237343e+01, -1.971893e+02, 3.568213e+02, -2.503223e+02, 0.0, 0.0),
    8: (-208.6725, -5.020523e-02, -4.314041e-01, -3.323453e+00, 1.830206e+01, -5.286698e+01, 7.459554e+01, -3.279505e+01, 0.0, 0.0),
    9: (1.192571, 5.768865e-01, -4.904417e+00, 4.104439e+01, -2.256471e+02, 7.981593e+02, -1.803021e+03, 2.480124e+03, -1.87196e+03, 5.884371e+02),
    10: (-3.402716, -2.509288e-01, -1.125075e+00, 1.038892e+01, -3.84438e+01, 9.043555e+01, -1.271533e+02, 1.002431e+02, -4.026377e+01, 6.23929e+00),
    11: (-27.32118, -7.455428e-01, 1.401397e+00, -2.896999e+00, 4.807534e+00, -5.028832e+00, 3.246259e+00, -1.26809e+00, 2.758064e-01, -2.566111e-02),
    12: (-5.754112, -5.035431e-01, 8.546452e-01, -1.311207e+00, 1.453903e+00, -1.125726e+00, 5.894328e-01, -1.983446e-01, 3.846234e-02, -3.218634e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
