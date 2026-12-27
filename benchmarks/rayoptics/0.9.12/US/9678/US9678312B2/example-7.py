"""US9678312B2/example-7: wide-angle lens, 7 elements, 3.18 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.18 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.0927, 0.8001, (1.7725, 49.6)),  # 1
    (3.7963, 3.4313, None),
    (26.6602, 1.7765, (1.95906, 17.47)),
    (-21.4485, 0.5499, None),
    (111.3638, 2.43, (1.755, 52.32)),  # 5
    (-7.6552, -0.0001, None),
    (0.0, 0.45, None),  # 7: stop
    (-6.4709, 0.7801, (1.95906, 17.47)),
    (34.3187, 0.4353, None),
    (-133.0608, 2.5054, (1.8061, 40.93)),  # 10
    (-5.2152, 0.1103, None),
    (8.0378, 4.3211, (1.618, 63.33)),
    (-7.7129, 1.716, None),
    (-4.7664, 1.0, (1.95906, 17.47)),
    (-20.1453, 1.2391, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 1.5626409e-03, -8.7944243e-03, 8.7496317e-03, -6.4157179e-03, 1.8458404e-03, -3.1824036e-04, 3.0943634e-04, -2.0505868e-04, 3.8881395e-05),
    11: (0.0, 7.8634808e-04, -3.1463332e-03, 3.0511927e-03, -1.7517304e-03, 3.1403495e-04, 6.0022067e-05, -2.0163278e-05, -6.7082195e-06, 1.8212528e-06),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
