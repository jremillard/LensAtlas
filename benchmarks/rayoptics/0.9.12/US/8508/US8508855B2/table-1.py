"""US8508855B2/table-1: camera lens, 6 elements, 1 mm, f/1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 71.921
STOP = 1  # not given in the patent
EPD = 1 / 1.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.447, 0.234, (1.5101, 56.2)),  # 1: stop
    (9.095, 0.054, None),
    (0.942, 0.221, (1.8, 48)),
    (-0.962, 0.014, None),
    (0.53, 0.147, (1.8, 48)),  # 5
    (0.708, 0.106, None),
    (-0.938, 0.054, (1.8467, 23.8)),
    (0.734, 0.062, None),
    (12.068, 0.17, (1.724, 55.3)),
    (-0.663, 0.108, None),  # 10
    (0.0, 0.806, (1.5163, 64.1)),
    (0.0, 0.072, None),
    (1.327, 0.18, (1.8061, 40.9)),
    (0.0, 0.06, None),
    (0.0, 0.108, (1.5163, 64.1)),  # 15
    (0.0, -0.002574, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    1: (0.0, 6.04753e+00, -4.78664e+00, -6.07153e+00, 4.48877e-01, 2.01341e+01, 2.03388e+01, 1.34286e+02),
    2: (0.0, 3.71334e+00, 1.83536e-01, -1.2913e+01, -1.05036e+01, 5.31486e+01, 1.2034e+02, -2.7379e+02),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
