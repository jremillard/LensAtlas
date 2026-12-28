"""US11460679B2/example-4: wide-angle lens, 5 elements, 1.1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.9939, 1.7093, (1.773, 49.61)),  # 1
    (2.3146, 2.4459, None),
    (28.0, 0.7, (1.535, 56.11)),
    (1.4639, 0.6923, None),
    (10.0, 1.2251, (1.921, 23.95)),  # 5
    (-5.4746, 0.9526, None),
    (0.0, 0.5534, None),  # 7: stop
    (2.4526, 1.4351, (1.535, 56.11)),
    (-0.9719, 0.05, None),
    (-0.8747, 0.4, (1.661, 20.37)),  # 10
    (-1.7068, 0.2, None),
    (0.0, 0.61, (1.517, 64.17)),
    (0.0, 1.9288, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -5.082356e-02, 1.777444e-02, -4.110065e-03, 3.49333e-04, 4.412087e-05, -7.720963e-06, 0.0),
    4: (0.0, -9.627426e-02, 6.549374e-02, -1.56397e-01, 2.167895e-01, -1.722172e-01, 6.959889e-02, -1.150863e-02),
    8: (0.0, 2.510352e-03, -1.483589e-02, 5.027399e-03, -1.533507e-02, 5.059361e-03, 0.0, 0.0),
    9: (-0.6138031, 2.235117e-01, -1.521749e-01, 1.546808e-01, -8.976253e-02, 2.687672e-02, -2.893949e-03, 0.0),
    10: (-0.9152282, 2.075226e-01, -1.600989e-01, 2.329474e-01, -1.6643e-01, 6.082811e-02, -9.278886e-03, 0.0),
    11: (-0.5327844, 7.351707e-02, -9.952516e-03, 3.833259e-02, -1.123927e-02, -5.114294e-03, 4.933013e-03, -1.282151e-03),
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
