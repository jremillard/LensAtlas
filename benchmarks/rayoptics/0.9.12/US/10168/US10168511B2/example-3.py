"""US10168511B2/example-3: wide-angle lens, 10 elements, 2.429 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.429 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.84997, 1.014, (1.755, 52.32)),  # 1
    (3.43528, 0.908, None),
    (56.33892, 0.563, (1.53112, 55.3)),
    (4.03326, 2.704, None),
    (-10.61342, 1.014, (1.59282, 68.62)),  # 5
    (6.40959, 0.18, None),
    (7.92207, 2.254, (1.883, 40.76)),
    (-9.13862, 2.268, None),
    (0.0, 0.225, None),  # 9: stop
    (7.81072, 1.046, (1.59201, 67.02)),  # 10
    (-5.87844, 0.225, None),
    (-7.77341, 0.563, (1.804, 46.58)),
    (3.52966, 2.166, (1.497, 81.54)),
    (-5.43673, 0.225, None),
    (5.5232, 2.212, (1.4971, 81.56)),  # 15
    (-3.6947, 0.225, None),
    (-5.48766, 0.563, (1.804, 46.58)),
    (5.18911, 2.383, (1.497, 81.54)),
    (-5.80642, 3.294, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -1.5616021e-17, 5.821827e-02, -1.6795855e-02, -4.4620314e-03, 2.7138794e-03, 2.1286316e-04, -2.6147784e-04, 3.9493957e-06, 1.4209536e-05, -1.7821525e-06),
    4: (-6.1427089, 1.6757237e-03, 6.5993745e-02, -1.3107042e-03, -1.4966086e-02, 2.9823671e-03, 2.7436081e-03, -1.1667856e-03, -7.8135836e-05, 1.0043735e-04, -1.3417545e-05),
    10: (0.0, 0.0, -2.7378967e-03, -8.2421224e-03, 7.6416136e-03, -3.4804569e-03, -9.6284705e-04, 2.0314291e-03, -2.0976277e-03, 1.2216191e-03, -2.9946897e-04),
    11: (0.0, 4.8800626e-17, -5.7264647e-03, -1.6312704e-04, -6.0027742e-03, 4.6198796e-03, 3.5371263e-03, -6.4904756e-03, 2.5242881e-03, 3.6751063e-05, -1.4938203e-04),
    15: (0.0, 4.7321421e-18, -3.450302e-03, 1.5410689e-03, 6.8116826e-05, -1.8641204e-03, 1.4333424e-03, -2.4307655e-04, -1.5906911e-04, 7.6879564e-05, -9.8313359e-06),
    16: (0.0, -4.7321421e-17, 4.2042678e-03, -1.5905808e-03, 4.6891768e-03, -5.10865e-03, 1.9350401e-03, 3.600294e-04, -5.3611634e-04, 1.6357494e-04, -1.7067375e-05),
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
