"""US10416410B2/example-3: camera lens, 10 elements, 23.479 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 23.479 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.80935, 1.221, (1.5168, 64.2)),  # 1
    (13.86141, 11.662, None),
    (28.2316, 4.535, (1.883, 40.76)),
    (-19.91396, 1.539, (1.68893, 31.07)),
    (115.8229, 3.849, None),  # 5
    (0.0, 3.864, None),  # 6: stop
    (-37.46229, 1.652, (1.85135, 40.1)),
    (101.98958, 0.375, None),
    (0.0, 4.363, (1.816, 46.62)),
    (-10.97737, 0.91, (1.68893, 31.07)),  # 10
    (409.90086, 3.817, (1.883, 40.76)),
    (-15.8897, 2.873, None),
    (-35.66547, 1.75, (1.8061, 40.73)),
    (-583.58957, 5.297, None),
    (-137.02433, 1.01, (1.78472, 25.68)),  # 15
    (39.76966, 3.063, (1.83481, 42.72)),
    (-130.11553, 10.864, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    7: (0.0, 0.0, -5.0859484e-05, 0.0, -7.3150562e-07, 0.0, -7.3366668e-09, 0.0, 1.4752281e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.0, 6.5707117e-05, 0.0, -1.0062069e-07, 0.0, -8.5773005e-09, 0.0, 5.3747108e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 5.8445955e-05, 9.4078976e-05, 3.3884775e-06, -1.5580692e-07, -8.2006928e-09, -7.9681535e-10, 8.8678822e-12, 7.3280732e-12, 1.1154491e-12, 5.0224221e-14, -7.8852029e-16, -5.1217622e-15, 3.4980616e-16, -1.089306e-16, 1.2621754e-17, 1.1656723e-18, 1.4904524e-19, -3.2811996e-20),
    14: (0.0, 5.9413305e-05, 9.563847e-05, 3.8722972e-06, -8.8569918e-08, -3.3680722e-08, -1.836859e-09, 1.0482375e-10, 3.1531137e-11, 4.5784355e-12, 3.0147554e-13, -3.3106384e-14, -7.9498759e-15, -1.6711317e-15, -9.2901449e-17, 1.4769206e-17, 3.9796371e-18, 4.7713118e-19, -7.9561222e-20),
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
