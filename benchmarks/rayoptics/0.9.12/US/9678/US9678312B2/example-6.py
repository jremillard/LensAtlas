"""US9678312B2/example-6: wide-angle lens, 7 elements, 3.08 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.08 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.8558, 0.78, (1.7725, 49.6)),  # 1
    (3.8087, 3.3814, None),
    (23.7653, 1.776, (1.95906, 17.47)),
    (-21.449, 0.5499, None),
    (207.8331, 2.4023, (1.755, 52.32)),  # 5
    (-7.6782, 0.15, None),
    (0.0, 0.4657, None),  # 7: stop
    (-6.3146, 0.8783, (1.95906, 17.47)),
    (28.2066, 0.5677, None),
    (-136.2051, 2.5977, (1.8061, 40.93)),  # 10
    (-5.2946, 0.1717, None),
    (7.4569, 3.65, (1.618, 63.33)),
    (-8.2615, 1.716, None),
    (-5.2432, 0.9001, (1.95906, 17.47)),
    (-17.1677, 1.8187, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 1.598928e-03, -8.9298886e-03, 8.7157162e-03, -6.357801e-03, 1.859176e-03, -3.2869423e-04, 3.0763949e-04, -2.0452576e-04, 3.9003095e-05),
    11: (0.0, 8.4588071e-04, -3.1804614e-03, 2.8686715e-03, -1.6330592e-03, 3.0027135e-04, 5.50532e-05, -1.9054416e-05, -6.1129327e-06, 1.6540106e-06),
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
