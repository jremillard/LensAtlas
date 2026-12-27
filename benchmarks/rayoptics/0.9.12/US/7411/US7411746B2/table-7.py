"""US7411746B2/table-7: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.147, 2.8, (1.6968, 55.5)),  # 1: stop
    (103.268, 0.1, None),
    (21.829, 1.1, (1.83399, 42.3)),
    (8.521, 7.22, None),
    (36.638, 1.14, (1.77617, 48.6)),  # 5
    (8.104, 6.0, (1.70992, 29)),
    (2239.858, 4.17, None),
    (-19.436, 2.7, (1.72916, 54.7)),
    (-8.327, 1.0, (1.72822, 27.4)),
    (0.0, 2.3, (1.69513, 54.4)),  # 10
    (-21.099, 0.1, None),
    (-66.857, 0.1, (1.52972, 42.7)),
    (-57.062, 2.59, (1.7725, 49.6)),
    (-15.214, 36.699072, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.195e-05, -1.0897e-08),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
