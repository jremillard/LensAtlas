"""US12276779B2/table-6: wide-angle lens, 8 elements, 2.867 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.867 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.188139, 0.595676, (1.743, 49.24)),  # 1
    (2.497203, 2.087965, None),
    (29.912433, 0.507404, (1.693, 53.2)),
    (5.13646, 0.572831, None),
    (7.535142, 1.443528, (1.851, 40.1)),  # 5
    (6.145891, 0.668986, None),
    (0.0, 0.137881, None),  # 7: stop
    (31.690277, 0.79915, (1.851, 40.1)),
    (-5.903793, 0.698934, None),
    (-28.701839, 1.159661, (1.623, 56.95)),  # 10
    (-4.181023, 0.199448, None),
    (9.974187, 2.244214, (1.618, 63.41)),
    (-3.164572, 0.448927, (1.74, 28.29)),
    (6.317043, 0.621246, None),
    (6.65193, 2.082304, (1.497, 81.56)),  # 15
    (-7.665571, 0.953293, None),
    (0.0, 0.5, (1.517, 64.21)),
    (0.0, 2.281574, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.049878e-02, -1.97375e-03, 1.016378e-04, -2.980398e-06),
    4: (0.0, 1.633213e-02, -1.492121e-03, -1.203e-04, 2.163429e-05),
    15: (0.0, -6.703593e-04, 4.079467e-05, -9.749596e-07, 2.555632e-08),
    16: (0.0, 1.554856e-03, -1.073089e-06, 3.37772e-06, -1.218454e-07),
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
print(json.dumps(out))
