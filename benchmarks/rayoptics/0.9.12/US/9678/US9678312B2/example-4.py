"""US9678312B2/example-4: wide-angle lens, 7 elements, 3.4 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.4 / 1.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.8076, 0.8701, (1.7725, 49.6)),  # 1
    (3.6816, 2.7626, None),
    (19.6892, 1.9233, (1.95906, 17.47)),
    (-19.6892, 0.5501, None),
    (81.4676, 2.4961, (1.755, 52.32)),  # 5
    (-7.4684, -0.0499, None),
    (0.0, 0.4502, None),  # 7: stop
    (-6.7488, 0.78, (1.95906, 17.47)),
    (18.1462, 0.6157, None),
    (-137.5217, 2.9412, (1.8061, 40.93)),  # 10
    (-5.5706, 0.5, None),
    (5.8894, 3.4501, (1.618, 63.33)),
    (-15.9126, 1.7246, None),
    (-5.59, 0.9976, (1.95906, 17.47)),
    (-15.1475, 1.0924, None),  # 15
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.3001, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 2.8831052e-03, -7.1809426e-03, 6.7052838e-03, -5.1981745e-03, 2.0532315e-03, -4.3760618e-04, 2.4653023e-04, -1.7726863e-04, 3.7952181e-05),
    11: (0.0, 1.539171e-03, -1.9822331e-03, 1.1596127e-03, -6.5185682e-04, 1.5973244e-04, 1.3147016e-05, -1.0955129e-05, -1.3564238e-06, 5.3489527e-07),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
