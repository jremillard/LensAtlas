"""US8670192B2/example-1: camera lens, 5 elements, 4.47 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.47 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-17.6041, 1.196, (1.58913, 61.1)),  # 1
    (3.2661, 2.2234, None),
    (7.8971, 3.4858, (1.804, 46.6)),
    (-6.5645, 0.6124, None),
    (0.0, 1.8245, None),  # 5: stop
    (-2.9893, 0.7, (1.61396, 25.5)),
    (6.4986, 0.15, None),
    (4.5835, 1.7131, (1.53389, 56)),
    (-5.2992, 0.2, None),
    (6.2366, 1.6, (1.53389, 56)),  # 10
    (-17.0323, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.517, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.3029384e-03, -6.761071e-04, -3.9816903e-04, -3.1362386e-05, 4.1906724e-05, 2.3912007e-05, -3.5945129e-05, -3.3457344e-06),
    7: (-1.0, -1.0985436e-03, -1.4718811e-03, -2.3103272e-04, 8.436362e-05, 4.6978272e-06, -1.9943087e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -3.1688661e-04, 3.5297098e-03, 2.6904688e-05, -4.8694885e-05, -1.837846e-05, -2.0745673e-07, -1.399764e-05, 7.0681945e-06),
    9: (-6.247, -3.4650517e-03, -4.783712e-04, 7.5059457e-06, 2.8582122e-04, 6.2949307e-05, 4.394002e-05, 0.0, 0.0),
    10: (-1.0, -2.7878716e-03, -2.0819553e-04, -3.7951051e-06, 1.5983528e-06, 3.2284896e-05, 3.8972381e-05, 0.0, 0.0),
    11: (-1.0, 1.7245646e-03, 1.469969e-04, -1.0376951e-04, -9.2806379e-05, 1.3937354e-05, 7.0946002e-05, 0.0, 0.0),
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
