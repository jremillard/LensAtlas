"""US10168511B2/example-1: wide-angle lens, 10 elements, 2.43 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.43 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.65187, 1.014, (1.755, 52.32)),  # 1
    (3.43523, 0.901, None),
    (13.59259, 0.563, (1.7433, 49.33)),
    (3.90267, 2.608, None),
    (-10.54914, 1.014, (1.59282, 68.62)),  # 5
    (6.30953, 0.18, None),
    (7.23031, 2.254, (1.883, 40.76)),
    (-10.82272, 2.547, None),
    (0.0, 0.225, None),  # 9: stop
    (7.09771, 1.112, (1.59201, 67.02)),  # 10
    (-5.44854, 0.225, None),
    (-8.64471, 0.563, (1.804, 46.58)),
    (3.44572, 2.19, (1.497, 81.54)),
    (-5.77768, 0.225, None),
    (6.1001, 2.206, (1.4971, 81.56)),  # 15
    (-3.56699, 0.225, None),
    (-5.56614, 0.563, (1.804, 46.58)),
    (5.0302, 2.235, (1.497, 81.54)),
    (-6.50113, 3.316, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 7.8080107e-18, 4.3766915e-02, -1.162642e-02, -3.4204537e-03, 1.8948308e-03, 2.3585042e-04, -2.0849159e-04, -1.7556099e-06, 1.2971052e-05, -1.6260427e-06),
    4: (-6.1420408, 1.0178207e-03, 5.6192121e-02, -5.1427741e-04, -1.2725928e-02, 2.4806158e-03, 2.5270711e-03, -1.0845483e-03, -7.0602398e-05, 9.6767421e-05, -1.3417545e-05),
    10: (0.0, 2.4833926e-17, -3.5120983e-03, -3.1293085e-03, 2.6779953e-03, -2.925293e-03, 1.2749621e-03, 1.0079888e-03, -2.3104476e-03, 1.4106915e-03, -3.126994e-04),
    11: (0.0, 7.0470218e-19, -4.6725899e-03, 4.5290302e-03, -9.5743491e-03, 4.1638547e-03, 5.1043092e-03, -6.6750702e-03, 2.2488318e-03, 7.4830577e-05, -1.2840299e-04),
    15: (0.0, -4.7321421e-18, -3.1642839e-03, 2.5200367e-03, -6.0142283e-04, -1.7534067e-03, 1.5354013e-03, -2.9845632e-04, -1.5677231e-04, 8.1179518e-05, -1.0661407e-05),
    16: (0.0, 9.4642841e-18, 4.2630474e-03, -1.1342408e-03, 4.415798e-03, -5.0484162e-03, 1.9781868e-03, 3.3416724e-04, -5.3466551e-04, 1.655437e-04, -1.7438084e-05),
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
