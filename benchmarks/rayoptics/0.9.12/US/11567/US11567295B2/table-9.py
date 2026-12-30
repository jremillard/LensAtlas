"""Wide-angle lens, 7 elements, 2.14 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (17.9043, 0.016324, -0.0057902, 0.0029506, -0.0014449, 0.00045295, -8.1463e-05, 6.2071e-06),
    4: (-45.7131, 0.061771, -0.029788, 0.039813, -0.046294, 0.037996, -0.016504, 0.002972),
    5: (-25.3415, 0.03109, -0.023458, -0.018045, 0.054094, -0.049601, 0.020867, -0.0034798),
    6: (-0.4395, 0.0032283, -0.0074923, 0.0039417, 0.00037418, -0.0035406, 0.0023105, -0.00047177),
    10: (-23.4196, 0.040675, -0.076121, 0.10345, -0.098284, 0.056092, -0.017191, 0.0021331),
    11: (-3.6797, 0.081032, -0.10332, 0.10015, -0.064718, 0.025348, -0.005417, 0.00047367),
    12: (-7.1228, -0.01564, -0.0042164, 0.022308, -0.018994, 0.0084131, -0.0020678, 0.00021097),
    13: (4.4515, -0.048204, 0.015088, 0.010468, -0.011887, 0.0058522, -0.0014783, 0.00014643),
    14: (27.1663, -0.057921, -0.073242, 0.014825, 0.023688, -0.016383, 0.0042248, -0.00039999),
    15: (-3.1277, 0.047323, -0.1115, 0.060008, -0.01813, 0.0031977, -0.00030879, 1.2737e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.8194, 1.0, 1.78),  # 1
    (2.1919, 1.4785, None),
    (26.285, 1.3, 1.67),
    (-11.5564, 0.2791, None),
    (-8.4738, 1.7333, 1.55),  # 5
    (-2.1087, 0.03, None),
    (0.0, 0.03, None),
    (6.1365, 2.0205, 1.76),
    (-4.8646, 0.03, None),
    (-3.8048, 0.5, 1.67),  # 10
    (6.387, 0.0839, None),
    (3.2879, 0.6877, 1.55),
    (13.2663, 0.8971, None),
    (10.0433, 0.5, 1.55),
    (5.1766, 0.3065, None),  # 15
    (0.0, 0.21, 1.53),
    (0.0, 0.3126, None),  # 17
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
