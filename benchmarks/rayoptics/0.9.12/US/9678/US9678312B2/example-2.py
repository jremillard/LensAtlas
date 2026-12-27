"""US9678312B2/example-2: wide-angle lens, 7 elements, 3.4 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.4 / 1.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.8051, 0.89, (1.7725, 49.6)),  # 1
    (3.6466, 2.8, None),
    (20.1911, 1.88, (1.95906, 17.47)),
    (-20.1911, 0.59, None),
    (70.2852, 2.54, (1.755, 52.32)),  # 5
    (-7.4778, -0.065, None),
    (0.0, 0.4, None),  # 7: stop
    (-6.6628, 0.8, (1.95906, 17.47)),
    (17.9478, 0.615, None),
    (-130.3315, 2.9, (1.8061, 40.93)),  # 10
    (-5.6039, 0.38, None),
    (5.8416, 3.4, (1.618, 63.33)),
    (-15.5255, 1.8, None),
    (-5.4343, 1.04, (1.95906, 17.47)),
    (-15.0563, 1.132, None),  # 15
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.3001, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 2.7342406e-03, -7.0495812e-03, 6.5596899e-03, -4.9972386e-03, 1.9475025e-03, -4.1777476e-04, 2.3569638e-04, -1.6651449e-04, 3.5311677e-05),
    11: (0.0, 1.4219633e-03, -1.962186e-03, 1.1927854e-03, -6.5437782e-04, 1.556015e-04, 1.3219287e-05, -1.0691312e-05, -1.3601172e-06, 5.291666e-07),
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
