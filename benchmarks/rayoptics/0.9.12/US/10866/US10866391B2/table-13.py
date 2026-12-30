"""Wide-angle lens, 4 elements, 2.1 mm, f/1.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.8763, 0.027718, -0.0057673, 0.00087383, -8.4358e-05, 4.9687e-06, -1.5908e-07, 2.0995e-09),
    2: (50.0, 0.066613, -0.023884, 0.0051463, -0.00059107, 1.7962e-05, 2.3107e-06, -1.5741e-07),
    3: (-1.6804, -0.057427, 0.055743, -0.045264, 0.01901, -0.004411, 0.00055396, -3.033e-05),
    4: (-2.696, 0.025305, 0.023294, 0.018381, -0.072852, 0.082071, -0.039615, 0.0079054),
    6: (-10.5679, -0.001504, -0.0017641, 0.00066516, -0.00015659, -1.8532e-05, 1.9529e-05, -2.299e-06),
    7: (-0.5322, -0.009406, -0.003903, 0.011226, -0.007414, 0.0023862, -0.00038885, 2.5727e-05),
    8: (-5.8571, 0.017037, -0.010356, 0.0064613, -0.0022809, 0.00040137, -3.53e-05, 1.248e-06),
    9: (-10.0865, 0.022279, -0.018947, 0.01133, -0.0038602, 0.00068129, -6.0241e-05, 2.1222e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.7698, 0.9534, 1.53),  # 1
    (-487.316, 0.0744, None),
    (1.38, 0.8574, 1.53),
    (1.8407, 0.7012, None),
    (0.0, 0.6111, None),  # 5
    (6.2261, 2.1416, 1.53),
    (-1.9498, 0.1425, None),
    (2.6213, 0.9402, 1.62),
    (3.4042, 1.5337, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.3451, None),  # 11
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
