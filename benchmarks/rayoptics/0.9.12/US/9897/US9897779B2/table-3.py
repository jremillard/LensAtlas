"""US9897779B2/table-3: miniature camera lens, 3 elements, 0.84 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.84 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.15, (1.5445, 56.98)),  # 1: stop
    (-1.23373, 0.246148, None),
    (-0.97389, 0.276354, (1.5445, 56.98)),
    (-0.50253, 0.08, None),
    (0.36652, 0.172973, (1.6425, 22.47)),  # 5
    (0.31306, 0.286431, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.332565, 7.36945e-02, 1.19965e+02, -2.80797e+03, 1.18365e+04, 6.49255e+05, -7.19958e+06),
    3: (1.070518, 1.94109e+00, 1.33024e+01, -2.6218e+02, 2.00454e+03, -4.8381e+03, 0.0),
    4: (0.18741, -2.3662e+00, 3.12577e+01, -5.39436e+01, -8.07817e+02, 4.3204e+03, 0.0),
    5: (-3.872297, 9.16459e-01, -1.63479e+01, 1.94595e+01, 2.77371e+01, -1.70967e+02, 0.0),
    6: (-1.01455, -4.01908e+00, -8.5664e-01, 2.64468e+01, -6.30522e+01, 4.95775e+01, 0.0),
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
