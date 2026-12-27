"""US9615008B2/example-3: wide-angle lens, 8 elements, 3.5 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.5 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.518, 0.8, (1.7725, 49.6)),  # 1
    (3.199, 1.2, None),
    (3.5051, 0.8, (1.8061, 40.88)),
    (2.3364, 1.8, None),
    (-28.7076, 1.76, (1.95906, 17.47)),  # 5
    (-10.8755, 0.1, None),
    (5.618, 0.8, (1.95906, 17.47)),
    (3.7971, 0.9, None),
    (6.1128, 2.2, (1.618, 63.33)),
    (-4.8719, 1.51, None),  # 10
    (0.0, 1.1, None),  # 11: stop
    (-38.9068, 1.3, (1.6968, 55.53)),
    (-5.8158, 0.71, None),
    (-3.4, 0.8, (1.95906, 17.47)),
    (-6.7284, 0.1, None),  # 15
    (24.538, 1.2, (1.7725, 49.6)),
    (-11.7677, 0.5, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 2.98, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.983412366, 2.3342799e-03, -3.4412273e-04, 1.0593991e-05, -3.9173272e-07),
    4: (-1.34470487, 1.0344955e-02, -6.5960619e-04, 4.0737099e-06, -2.6196174e-06),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
