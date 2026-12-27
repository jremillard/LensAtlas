"""US10976522B2/table-31: miniature camera lens, 5 elements, 9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 9 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.767, 4.785, (1.55332, 71.7)),  # 1
    (5.076, 3.536, None),
    (-33.854, 3.374, (1.68893, 31.2)),
    (50.331, 4.289, None),
    (0.0, 0.547, None),  # 5: stop
    (5.32, 1.738, (1.55332, 71.7)),
    (-6.108, 0.732, None),
    (85.462, 0.7, (1.80809, 22.8)),
    (6.679, 0.315, None),
    (8.614, 2.467, (1.55332, 71.7)),  # 10
    (-8.288, 2.072, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.0, 7.00905e-07, 5.65264e-06, -1.02244e-06, 4.54297e-08, -1.09151e-09, 9.71866e-12, 2.82733e-14, -6.07124e-16),
    2: (-1.0, -3.41674e-04, 7.93703e-05, -6.9004e-06, 9.07237e-07, -5.26223e-08, 9.69389e-10, 0.0, 0.0),
    3: (-1.0, 2.86031e-03, -9.24875e-05, -1.68689e-06, 8.75093e-08, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.35317e-03, -4.55561e-04, 2.98937e-05, 8.11515e-07, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.24229e-03, -3.07854e-04, -9.15142e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.37758e-03, -2.20321e-04, -1.43761e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.60292e-04, 1.34459e-03, -4.39174e-04, 6.25012e-05, -3.84598e-06, 0.0, 0.0, 0.0),
    11: (0.0, -2.05502e-02, 5.05222e-03, -7.41569e-04, 6.35498e-05, -2.51475e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
