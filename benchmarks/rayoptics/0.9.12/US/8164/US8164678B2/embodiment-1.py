"""US8164678B2/embodiment-1: miniature camera lens, 4 elements, 3.54 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.54 / 3.5

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.61477, -0.00815605, 0.0561571, -0.116253, 0.0575516, 0.137884, -0.498774, 0.486175, -0.220627),
    2: (-3.11534, -0.0347923, -0.027811, -0.027985, -0.122236, -0.164778, 0.326059, 0.732553, -0.764147),
    3: (-5.072, -0.0293524, -0.121186, -0.0384044, 0.159336, -0.482238, -0.0656142, 1.86872, -1.3306),
    4: (-0.0764345, 0.00838379, -0.206108, 0.255144, -0.288716, -0.0917907, 0.256292, 0.201903, -0.216144),
    5: (2.42542, -0.0118793, -0.0219443, 0.156015, 0.0681809, -0.131291, -0.0589475, 0.126526, -0.0498378),
    6: (-3.53336, -0.00360425, -0.113685, 0.0836415, -0.0117299, 0.016793, 0.0328127, 0.0264235, -0.0312314),
    7: (-0.952712, 0.0382535, -0.10273, -0.0421468, 0.0254394, 0.0394663, -0.0177031, -0.00630499, 0.00354101),
    8: (-5.32208, -0.0240321, -0.270063, 0.271756, -0.0815005, -0.0406561, 0.0146757, 0.0120422, -0.00500734),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.02265, 0.641, (1.512, 57)),  # 1: stop
    (-3.4863, 0.069, None),
    (4.7567, 0.447, (1.611, 27)),
    (1.44646, 0.586, None),
    (-3.7493, 0.842, (1.533, 55.5)),  # 5
    (-0.7445, 0.072, None),
    (20.7867, 0.43, (1.533, 55.5)),
    (0.86722, 0.6, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.551, None),  # 10
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
