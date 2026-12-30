"""Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.05  # no value depends on it

POSITIONS = {  # d28, d30, d41
    1: (2.8812, 2.1201, 0.3994),
    2: (1.6538, 2.4791, 1.2678),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.720476226, 0.0575006814, -0.0172972594, 0.000797691844, 0.00157132058, -0.000518503593, 1.93557046e-05, 2.25310382e-05, -4.27161375e-06, -2.08528647e-07, 1.42969725e-07, -8.81157296e-09, -1.96414701e-09, 2.70277271e-10, 7.39423462e-12, -2.88172434e-12, 7.49579344e-14, 1.11036186e-14, -5.78506271e-16),
    2: (-1.344494389, 0.0678906885, -0.0293415712, 0.00538981746, 0.000432516564, -0.000115006799, -0.000117066206, 3.91433642e-05, -8.72372255e-08, -1.75904815e-06, 1.97563675e-07, 3.47096985e-08, -7.02160093e-09, -2.92194522e-10, 1.14703851e-10, -2.38412308e-13, -8.85553448e-13, 1.10267166e-14, 2.68472348e-15),
    23: (-4.15411613, 0.0, 0.00286429932, -0.00115050329, 0.00113239238, -0.00104674457, 0.000476743637, 2.5687583e-05, -0.000112253925, 2.37814097e-05, 1.0828541e-05, -4.26448341e-06, -3.40367212e-07, 3.0840229e-07, -1.17538677e-08, -1.01818415e-08, 9.62485431e-10, 1.27111026e-10, -1.61726141e-11),
    24: (-2.17118171, 0.0, 0.00345041376, 0.0016898875, -0.00171836545, 0.000200209337, 0.000480310331, -0.000210850001, -3.68072935e-05, 3.4220322e-05, 1.46962438e-07, -3.01850339e-06, 2.13772689e-07, 1.55548465e-07, -1.80810226e-08, -4.25599033e-09, 6.21337245e-10, 4.71035459e-11, -7.848179e-12),
    27: (-1.0, 0.0, -0.00028923996, 0.000148490918, -1.06705449e-05, -3.61122708e-05, 6.76550318e-06, 1.17949562e-06, -3.08590935e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    28: (-1.0, 0.0, -0.000140539423, 9.6070701e-05, 4.34184025e-06, -2.69340928e-05, 4.33647796e-06, 9.18024094e-07, -2.05676424e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d28, d30, d41):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-5.9079, 1.0788, 1.53158),  # 1
        (-25.4736, 0.589, None),
        (9.7505, 0.3596, 1.7725),
        (4.7786, 1.0706, None),
        (7.3025, 0.2597, 1.84666),  # 5
        (3.7145, 1.0392, None),
        (7.0365, 0.2199, 1.713),
        (2.9665, 2.9612, None),
        (-4.1804, 1.0989, 1.48749),
        (-17.9678, 0.166, None),  # 10
        (-8.7274, 1.4976, 1.51742),
        (-5.7455, 0.6047, None),
        (14.6763, 0.9824, 1.8061),
        (-61.1918, 2.1942, None),
        (0.0, 0.5491, 1.7495),  # 15
        (-12.7883, 8.0145, None),
        (9.5882, 2.5766, 1.497),
        (-5.825, 0.2817, 1.84666),
        (-13.8999, 0.0198, None),
        (0.0, 0.2797, 1.84666),  # 20
        (5.9495, 3.1498, 1.497),
        (-8.4749, 0.2428, None),
        (-4.904, 0.6793, 1.51007),
        (-4.3065, 5.7618, None),
        (10.7729, 1.5956, 1.80518),  # 25
        (46.2731, 16.8001, None),
        (-7.9915, 0.6993, 1.51007),
        (-8.6678, d28, None),
        (8.2588, 1.6388, 1.7725),
        (0.0, d30, None),  # 30
        (34.0741, 0.1998, 1.84666),
        (4.3536, 0.9561, 1.5168),
        (-33.8351, 0.0801, None),
        (16.2834, 0.5492, 1.80518),
        (-34.9191, 1.4025, None),  # 35
        (0.0, 2.7898, None),
        (-3.2753, 0.1998, 1.7725),
        (5.3721, 1.5291, 1.497),
        (-5.3721, 0.0821, None),
        (25.631, 1.7951, 1.497),  # 40
        (-4.3429, d41, None),
        (26.1649, 0.718, 1.84666),
        (-26.1649, 2.5419, None),
        (0.0, 5.2045, 1.51633),
        (0.0, 0.0, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
