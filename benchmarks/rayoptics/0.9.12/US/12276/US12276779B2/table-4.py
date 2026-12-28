"""US12276779B2/table-4: wide-angle lens, 8 elements, 2.869 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.869 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.444544, 0.948576, (1.901, 37.05)),  # 1
    (2.478588, 1.979128, None),
    (-7.276827, 1.503437, (1.808, 40.92)),
    (-24.800514, 0.619772, None),
    (-6.76866, 0.799977, (2.001, 25.44)),  # 5
    (-3.96491, 0.097371, None),
    (0.0, 0.498173, None),  # 7: stop
    (-6.659714, 1.138742, (1.456, 90.27)),
    (-2.84442, 0.591979, None),
    (18.410316, 1.394841, (1.593, 68.53)),  # 10
    (-5.273844, 0.706392, None),
    (-6.653891, 0.449775, (1.762, 26.61)),
    (3.522044, 2.114917, (1.593, 68.53)),
    (-19.868479, 0.199853, None),
    (8.927626, 1.457178, (1.497, 81.52)),  # 15
    (-20.0, 0.953293, None),
    (0.0, 0.5, (1.517, 64.21)),
    (0.0, 2.046675, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.056794, 6.877634e-03, -1.489699e-04, -5.843273e-05, 4.807285e-06, 0.0),
    4: (-49.785479, 1.790657e-02, 1.159873e-03, 4.991502e-05, 3.981873e-05, 0.0),
    15: (4.409979, -9.243431e-04, -5.623354e-05, -8.185366e-08, -6.693897e-07, 1.425841e-08),
    16: (-3.477865, 1.122641e-03, -7.09766e-05, 1.075966e-05, -1.610196e-06, 5.136719e-08),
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
