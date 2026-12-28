"""US9753256B2/example-5: camera lens, 6 elements, 9.72 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.6032, 1.3, (1.5891, 61.1)),  # 1
    (5.6032, 1.71617, None),
    (12.8058, 2.5, (1.5176, 63.5)),
    (-15.0189, 0.1, None),
    (6.4326, 2.65, (1.883, 40.8)),  # 5
    (16.495, 0.97343, None),
    (0.0, 0.30013, None),  # 7: stop
    (-60.3046, 0.70002, (1.9229, 18.9)),
    (5.3341, 1.01135, None),
    (-13.5096, 2.41838, (1.883, 40.8)),  # 10
    (-7.2075, 0.10012, None),
    (7.9925, 2.30001, (1.618, 63.3)),
    (-100.0, 4.7, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.33203, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-1.0, -1.5956838e-03, 1.6278411e-03, -8.9229534e-04, 2.763466e-04, -4.0595779e-05, -1.5036099e-05, 7.9513119e-06, -1.1015155e-06),
    4: (-1.0, -7.5282923e-04, 7.6954353e-04, -7.4759447e-04, 1.8316344e-04, -1.2693897e-05, -6.2600067e-06, 1.7732812e-06, -2.4531953e-07),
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
