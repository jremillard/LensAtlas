"""US12287458B2/embodiment-3: camera lens, 5 elements, 31.06 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 31.06 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.375, 3.6, (1.545, 56.1)),  # 1
    (7417.427, 0.054, None),
    (0.0, 1.595, None),  # 3: stop
    (-186.848, 1.607, (1.679, 18.4)),
    (12.193, 0.536, None),  # 5
    (-41.424, 2.982, (1.651, 21.5)),
    (-15.189, 0.13, None),
    (6.199, 1.047, (1.66, 20.4)),
    (5.798, 0.805, None),
    (4.83, 0.75, (1.534, 56)),  # 10
    (4.548, 10.0, None),
    (0.0, 0.56, (1.517, 64.2)),
    (0.0, 8.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.37059, -2.384e-05, -5.5416e-06, 2.9208e-07, -1.9716e-08, 5.0832e-10, -7.372e-12, 0.0),
    2: (-90.0, -9.5852e-05, 4.1681e-06, 1.8694e-08, -4.2064e-08, 1.3514e-09, -1.4466e-11, 0.0),
    4: (-18.251, -2.0123e-03, 2.3585e-04, -1.6869e-05, 7.0885e-07, -1.7836e-08, 2.0009e-10, 0.0),
    5: (-11.307, -3.816e-03, 5.1289e-04, -4.4473e-05, 2.1848e-06, -5.594e-08, 5.3627e-10, 0.0),
    6: (-43.094, -4.1435e-04, 2.184e-04, -2.3805e-05, 1.2412e-06, -2.313e-08, -2.5683e-10, 8.9508e-12),
    7: (-77.206, 5.4668e-04, 2.6392e-06, -2.9809e-06, 5.5885e-07, -3.6933e-08, 1.2583e-09, -1.8223e-11),
    8: (-4.2992, 1.0492e-03, -1.543e-04, 1.6736e-05, -1.0873e-06, 4.1635e-08, -7.7782e-10, 4.3106e-12),
    9: (-12.143, 1.8323e-03, -2.2306e-04, 2.5659e-05, -2.1316e-06, 1.0798e-07, -2.7107e-09, 2.3726e-11),
    10: (-6.2975, -8.7351e-04, -1.853e-04, 2.1446e-05, -1.688e-06, 9.4639e-08, -2.8539e-09, 3.2775e-11),
    11: (-3.3277, -2.1803e-03, 1.8304e-05, -3.6513e-07, 1.7755e-07, -7.3825e-09, 1.3052e-12, 2.6832e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
