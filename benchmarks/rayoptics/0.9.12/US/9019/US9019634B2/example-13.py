"""US9019634B2/example-13: camera lens, 6 elements, 0.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.4108, 1.65017, (1.883, 40.8)),  # 1
    (4.221, 2.99994, None),
    (26.9795, 1.08895, (1.5339, 55.9)),
    (1.4324, 1.74913, None),
    (-20.803, 1.8704, (1.6335, 23.6)),  # 5
    (-4.6173, 0.8809, None),
    (0.0, 0.22004, None),  # 7: stop
    (3.801, 2.39372, (1.6779, 55.3)),
    (-3.7756, 0.43913, None),
    (-2.9576, 0.69143, (1.9229, 18.9)),  # 10
    (10.808, 0.1647, None),
    (3.3054, 1.88014, (1.5339, 55.9)),
    (-1.9183, 2.19961, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.00045, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 1.3600789e-03, -4.9566783e-04, -6.0617245e-04, -1.1418766e-04, 2.3880621e-04, -7.099183e-05),
    4: (-1.0, -1.0005303e-02, -1.0185862e-03, 1.1874268e-03, 3.6890752e-03, 7.8096094e-04, -4.7291234e-04),
    5: (-1.0, -8.6920852e-04, -2.8453992e-03, 5.924204e-04, 1.2820077e-03, 6.0342051e-04, -4.4211263e-05),
    6: (-1.0, -9.9929881e-03, 6.3050145e-03, 8.3431424e-04, -1.2058447e-03, -7.8286597e-04, 5.8830193e-04),
    12: (-1.0, -4.7546954e-03, -4.8877353e-03, 5.7101388e-04, 1.367224e-03, 5.7840065e-04, -1.3700312e-04),
    13: (-1.0, 9.6379755e-03, 1.3486884e-02, 2.5672676e-03, 1.8558555e-05, 5.1177438e-05, 4.1403857e-04),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
