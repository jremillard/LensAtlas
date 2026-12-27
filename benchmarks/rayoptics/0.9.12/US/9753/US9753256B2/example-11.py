"""US9753256B2/example-11: camera lens, 6 elements, 9.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.3238, 1.70002, (1.5891, 61.1)),  # 1
    (5.5988, 1.50007, None),
    (-5000.1, 2.25042, (1.618, 63.3)),
    (-13.036, 0.10001, None),
    (5.4663, 2.50046, (1.8061, 40.9)),  # 5
    (15.2528, 0.70092, None),
    (0.0, 0.29998, None),  # 7: stop
    (-68.2671, 0.70019, (1.9229, 18.9)),
    (5.3069, 0.80022, None),
    (-12.0037, 2.90042, (1.883, 40.8)),  # 10
    (-7.0314, 0.10004, None),
    (8.2763, 2.29998, (1.618, 63.3)),
    (-80.0, 5.0, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.23314, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, -7.331349e-04, 1.9417616e-03, -1.021513e-03, 4.998467e-04, -1.2703749e-04, 1.4913582e-05),
    6: (-1.0, -1.7675754e-03, 3.2721791e-03, -3.3779271e-03, 1.7785016e-03, -4.8776398e-04, 5.7019364e-05),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
