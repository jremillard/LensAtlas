"""Zoom lens, 9 elements, -4.063 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d2, d8, d14, d20
    1: (2.1462235, 0.6178767, 2.7002593, 3.3309219),
    2: (0.7959062, 1.9681939, 1.3499421, 4.6812391),
    3: (0.1997339, 2.5643663, 0.7537697, 5.2774115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (5.98, -0.00441, -0.00771, 0.00197, -0.000137, -6.81e-06, 5.21e-07),
    4: (-0.116, -0.000561, -0.00153, -0.000187, 0.000172, -1.75e-05, 5.97e-07),
    5: (1.57, -0.0355, 0.00275, -0.000157, 3.38e-05, -2.42e-06, 3.76e-08),
    6: (1.06, -0.0731, 0.0131, -0.00248, 0.000304, -1.91e-05, 5.35e-07),
    7: (3.32, -0.048, 0.00606, -0.00104, 0.000141, -9.36e-06, 3.08e-07),
    8: (-0.813, -0.0288, 0.0031, -0.000243, -4.12e-06, 2e-06, -4.74e-08),
    9: (3.03, -0.00237, -0.00486, 0.00104, -9.09e-05, 4.25e-06, -8.59e-08),
    10: (-4.63, -0.00481, -0.00196, 0.000436, -2.27e-05, 4.54e-07, 2.84e-09),
    11: (-11.6, -0.0512, 0.0181, -0.00213, 0.000108, -2.7e-06, 5.38e-08),
    12: (-2.4, -0.0594, 0.0202, -0.00193, -8.55e-05, 1.99e-05, -6.24e-07),
    13: (-19.8, 0.0441, -0.0134, 0.00189, -9.73e-05, 1.37e-06, -2.88e-08),
    14: (-6.18, 0.00578, 0.00274, -0.0013, 0.000279, -2.63e-05, 9.19e-07),
    15: (-0.856, 0.0768, -0.051, 0.0408, -0.0172, 0.00354, -0.000293),
    16: (-17.5, -0.0466, -0.00147, 0.0133, -0.0054, 0.000869, -5e-05),
    17: (-0.195, -0.0435, 0.00503, 0.00424, -0.00203, 0.00035, -2.08e-05),
    18: (-1.6, -0.00028, 0.000932, -2.1e-05, -0.000307, 8.12e-05, -5.27e-06),
    19: (-0.959, -0.0082, 0.00163, -0.000244, -6.22e-05, 3.61e-05, -4.59e-06),
    20: (4.92, 0.00137, 0.021, -0.0182, 0.0101, -0.0025, 0.000243),
}  # fmt: skip


def rows(d2, d8, d14, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.0, 1.5168),  # 1
        (0.0, d2, None),
        (12.6001285, 1.8618164, 1.497),
        (-2.4284901, 0.1000558, None),
        (5.1981612, 0.8151989, 1.72916),  # 5
        (4.0406229, 0.1317719, None),
        (6.1672123, 0.5000621, 1.84666),
        (2.5408776, d8, None),
        (7.0903482, 2.0309815, 1.72916),
        (-1.0205849, 0.0999677, None),  # 10
        (2.0981862, 0.5002233, 1.84666),
        (0.6066385, 0.6924815, None),
        (1.8469872, 1.5414085, 1.834),
        (-4.7293457, d14, None),
        (-1.2056392, 0.5003516, 1.69895),  # 15
        (5.2124305, 0.1017965, None),
        (5.6816834, 1.150607, 1.72916),
        (-2.6666111, 0.0999953, None),
        (1.8941035, 5.6019242, 1.497),
        (-10.9930092, d20, None),  # 20
        (0.0, 0.3, 1.5168),
        (0.0, 1.1735813, None),  # 22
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
