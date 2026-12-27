"""US9507127B2/example-4: camera lens, 7 elements, 4.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.5671, 0.7999, (1.7725, 49.6)),  # 1
    (3.9995, 2.2, None),
    (-64.5178, 2.7, (1.9229, 20.9)),
    (-9.6381, 0.2497, None),
    (30.8617, 3.55, (1.618, 63.3)),  # 5
    (-7.0917, 0.2, None),
    (0.0, 0.7496, None),  # 7: stop
    (-10.5844, 0.8, (1.9229, 18.9)),
    (10.8471, 0.6, None),
    (-82.7195, 3.0, (1.8061, 40.9)),  # 10
    (-7.0089, 0.1072, None),
    (7.6129, 3.6, (1.618, 63.3)),
    (-7.6128, 0.8502, None),
    (-5.4925, 0.8999, (1.6034, 38)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.80562, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, -1.3702487e-05, 7.9431611e-04, -1.1899369e-03, 2.1183448e-04, 4.6400135e-07, 6.5081839e-05, -3.555683e-05, 4.9959536e-06, 0.0),
    10: (0.0, -1.656006e-03, 4.7231665e-03, -4.9882551e-03, 1.5846179e-03, 6.2284621e-04, -4.902867e-04, 2.0449961e-05, 4.1227663e-05, -7.6257982e-06),
    11: (0.0, 2.1959441e-03, -2.9599396e-03, 1.1861529e-03, 5.2111461e-04, -5.6640934e-04, 9.398437e-05, 4.5098336e-05, -1.9218804e-05, 2.074127e-06),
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
