"""US8670192B2/example-11: camera lens, 5 elements, 4.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.45 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-20.6876, 1.196, (1.58913, 61.1)),  # 1
    (3.2342, 1.9998, None),
    (7.0374, 3.4858, (1.804, 46.6)),
    (-6.624, 0.7344, None),
    (0.0, 1.5965, None),  # 5: stop
    (-3.044, 0.7, (1.61396, 25.5)),
    (6.5061, 0.15, None),
    (4.7528, 1.7667, (1.53389, 56)),
    (-5.2625, 0.2, None),
    (5.9372, 1.6, (1.53389, 56)),  # 10
    (-15.9569, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.9678, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.2820765e-03, -1.2352655e-03, -5.5678464e-04, -2.8296771e-05, 6.6937122e-05, 3.3885141e-05, -3.8453317e-05, -1.0429531e-05),
    7: (-1.0, -1.8803077e-03, -1.6400649e-03, -3.0771395e-04, 7.3037624e-05, 1.7425138e-05, -2.2032529e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1280643e-03, 3.4334312e-03, 4.9428824e-05, -3.898649e-05, -1.8869013e-05, -2.3535064e-06, -1.5371632e-05, 6.0821184e-06),
    9: (-6.247, -3.2533317e-03, -3.1756872e-04, 5.3206875e-05, 2.9519968e-04, 6.9578277e-05, 4.3240961e-05, 0.0, 0.0),
    10: (-1.0, -2.5254415e-03, -1.7810999e-04, 1.3346522e-05, 1.0968766e-05, 3.7021783e-05, 3.8744691e-05, 0.0, 0.0),
    11: (-1.0, 1.3112888e-03, 1.221996e-04, -1.0953295e-04, -9.6297224e-05, 1.3114347e-05, 6.96928e-05, 0.0, 0.0),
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
