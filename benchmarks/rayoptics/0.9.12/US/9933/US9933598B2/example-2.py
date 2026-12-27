"""US9933598B2/example-2: wide-angle lens, 6 elements, 2.68 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.68 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.148, 1.0, (1.804, 46.58)),  # 1
    (4.057, 1.5074, None),
    (56.3603, 0.979, (1.53112, 55.3)),
    (3.8855, 1.8527, None),
    (-125000.0, 2.0453, (1.804, 46.58)),  # 5
    (-6.6789, 1.7783, None),
    (0.0, 0.8487, None),  # 7: stop
    (-39.1619, 1.2, (1.53112, 55.3)),
    (-11.2414, 0.8753, None),
    (4.3505, 2.7492, (1.61881, 63.85)),  # 10
    (-3.3303, 0.135, None),
    (-4.4089, 1.0105, (1.92286, 18.9)),
    (-57.9408, 3.8682, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (0.0, 6.2301946e-18, 2.7180914e-02, -1.1486177e-02, 2.7156749e-03, -2.423532e-04, -1.8511901e-04, 6.4033603e-05, -6.1329234e-06),
    4: (0.0, 6.1742992e-18, 3.0182418e-02, -9.6427394e-03, 3.1245738e-03, -4.4139666e-04, -4.2756046e-04, 6.4189346e-05, 9.2727708e-06),
    8: (0.0, -2.4380374e-17, -3.8356292e-03, -1.1029338e-02, 1.5400501e-02, -9.7081626e-03, 1.43231e-03, 9.3783844e-04, -3.3726212e-04),
    9: (0.0, -5.1746399e-17, -1.6057846e-02, -3.2040098e-03, 7.4058969e-03, -4.1098711e-03, 6.4374836e-04, 2.1569772e-04, -7.9930065e-05),
    10: (0.0, 0.0, -8.183747e-03, -5.1940199e-04, 1.9668779e-03, -4.5759219e-04, -1.1655313e-04, 7.5297509e-05, -8.2799491e-06),
    11: (0.0, 0.0, 8.1284816e-03, 2.2511619e-03, -2.7505922e-03, 1.2355379e-03, -1.8247034e-05, -1.3689137e-04, 3.4250884e-05),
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
