"""US8351137B2/table-3: miniature camera lens, 3 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.543, 0.062, (1.52, 40)),  # 1
    (0.0, 0.113, (1.5, 70)),
    (0.0, 0.252, None),  # 3: stop
    (-0.559, 0.218, (1.52, 40)),
    (-0.412, 0.037, None),  # 5
    (1.058, 0.268, (1.52, 40)),
    (0.419, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.985344, 3.9830692e-01, 7.9734491e+01, -4.2934651e+03, 1.269583e+05, -2.1636741e+06, 2.0373372e+07, -8.4342272e+07),
    4: (1.009072, 3.8627566e+00, -9.9620944e+01, 3.3191778e+03, -2.3083127e+04, -1.81668e+05, 3.0436251e+06, -1.1724432e+07),
    5: (-0.3657169, -1.3213484e+00, 4.1887818e+01, 2.4293475e+02, -1.8596716e+03, 6.5581914e+04, -7.3004887e+05, 2.1797346e+06),
    6: (-26.07048, -8.3314915e+00, 5.0785626e+01, -8.7098172e+01, -3.4610506e+02, -9.4494374e+02, 2.2733869e+04, -6.5926447e+04),
    7: (-4.562179, -4.111591e+00, 1.6799286e+01, -5.380389e+01, 7.1812073e+01, -2.4609396e+02, 1.238599e+03, -1.9430817e+03),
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
