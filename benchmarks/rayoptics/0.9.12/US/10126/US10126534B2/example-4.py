"""US10126534B2/example-4: wide-angle lens, 10 elements, 2.421 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.421 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.5899, 1.014, (1.8, 29.84)),  # 1
    (3.43523, 0.901, None),
    (22.13665, 0.563, (1.53112, 55.3)),
    (3.92328, 2.697, None),
    (-10.5576, 0.676, (1.59282, 68.62)),  # 5
    (4.4798, 0.354, None),
    (5.65265, 2.254, (1.883, 40.76)),
    (-8.84809, 2.335, None),
    (0.0, 0.225, None),  # 9: stop
    (12.32374, 0.923, (1.53112, 55.3)),  # 10
    (-4.82235, 0.225, None),
    (-8.60787, 0.563, (1.804, 46.58)),
    (4.06367, 2.159, (1.497, 81.54)),
    (-4.33714, 0.225, None),
    (9.33876, 1.679, (1.53112, 55.3)),  # 15
    (-4.80008, 0.225, None),
    (-6.2805, 0.563, (1.7847, 26.29)),
    (7.54633, 2.087, (1.497, 81.54)),
    (-6.0017, 3.369, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 7.8080107e-18, 6.208495e-02, -2.0852102e-02, -3.4872424e-03, 3.2684858e-03, 1.3933303e-05, -2.9704765e-04, 1.8415046e-05, 1.4988031e-05, -2.2280805e-06),
    4: (-5.8400882, 1.4355447e-03, 7.0875828e-02, -3.309845e-03, -1.7685507e-02, 4.7581531e-03, 3.1368468e-03, -1.5125208e-03, -9.6980978e-05, 1.1927349e-04, -1.3417545e-05),
    10: (0.0, 1.7738518e-17, -7.1008779e-03, -1.0008876e-02, 8.4161945e-03, -4.1902447e-03, -1.3764299e-03, 1.815522e-03, -1.7262444e-03, 1.2662061e-03, -4.2174287e-04),
    11: (0.0, 7.0470218e-18, -7.8087995e-03, -1.5389961e-03, -5.1003425e-03, 4.3172143e-03, 2.7710593e-03, -6.6192668e-03, 2.9163806e-03, 5.5102849e-05, -2.283605e-04),
    15: (0.0, -4.7321421e-18, -4.5983881e-03, 1.0858647e-03, 5.0603493e-04, -2.174928e-03, 1.3955184e-03, -1.8376374e-04, -1.679847e-04, 7.3550751e-05, -8.8871992e-06),
    16: (0.0, 1.8928568e-17, 4.9204708e-04, -3.1187477e-03, 6.0074345e-03, -5.5116607e-03, 1.7483359e-03, 4.6890997e-04, -5.3821675e-04, 1.5614444e-04, -1.6020649e-05),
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
