"""US9507127B2/example-6: camera lens, 7 elements, 4.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.1263, 1.2289, (1.883, 40.8)),  # 1
    (3.9064, 1.8493, None),
    (-268.58, 2.6042, (1.9229, 20.9)),
    (-11.0433, 0.2496, None),
    (11.821, 3.7999, (1.618, 63.3)),  # 5
    (-6.2233, 0.2, None),
    (0.0, 0.6999, None),  # 7: stop
    (-16.955, 0.8926, (1.9229, 18.9)),
    (8.1639, 0.7, None),
    (-18.5875, 3.0, (1.8061, 40.9)),  # 10
    (-6.6535, 0.1072, None),
    (6.8502, 3.1999, (1.618, 63.3)),
    (-6.5074, 0.8866, None),
    (-4.8272, 0.8502, (1.6727, 32.1)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.2046, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 5.5611665e-04, -2.8957254e-04, 2.1546567e-04, 2.7371811e-05, 6.8076988e-07, -6.0812828e-07, -1.7060354e-07, 1.3310841e-07, 6.9530754e-08),
    4: (0.0, -1.0796015e-03, 1.7780246e-03, -4.491825e-04, 2.3098774e-06, 3.6813847e-05, 7.301641e-06, -2.1671133e-06, -1.184949e-06, 3.4143351e-07),
    10: (0.0, 1.9644312e-05, -1.0102628e-03, -1.7192549e-04, -3.2566683e-05, -1.3779002e-05, -9.4373256e-06, -5.6345639e-06, -1.1508838e-06, 9.5053859e-07),
    11: (0.0, 1.8514892e-03, -2.0314541e-03, 5.2764382e-04, 4.969579e-05, -2.6460249e-05, -1.0426289e-05, -1.4972542e-06, 3.908898e-07, 3.4510843e-07),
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
