"""Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.39 to 2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.05  # no value depends on it

POSITIONS = {  # d24, d27, d40
    1: (19.5952, 2.7914, 0.4142),
    2: (18.3401, 3.2528, 1.2079),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.830027822, 0.02869374890771, -0.003299929746577, 0.0008166012153013, -3.11271928059e-05, -0.0002374801897281, 8.754343195923e-05, -3.26931365442e-08, -5.021070925974e-06, 6.064468053091e-07, 1.100171385039e-07, -2.453187568112e-08, -6.792559219672e-10, 4.330890413731e-10, -1.12175874172e-11, -3.688508438723e-12, 1.984973264886e-13, 1.237666496467e-14, -8.823002842859e-16),
    2: (-6.000000057, 0.02962654473749, -0.005868414673488, 0.002461203018737, -0.001034461654788, 0.0001066902568921, 5.452195942905e-05, -9.270559242202e-06, -2.996804302782e-06, 6.399879086401e-07, 7.333894898362e-08, -2.133806443529e-08, -6.237491947594e-10, 3.666859203401e-10, -4.789593849984e-12, -3.197201381918e-12, 1.228696384604e-13, 1.11476203074e-14, -6.155581092616e-16),
    21: (0.0, -4.188811056957e-19, 0.004078550707994, -0.0008470023346477, 0.0003292097295554, 0.0001303224035697, -0.0001443103723102, -1.616711316188e-05, 2.081522226272e-05, 1.584589079253e-06, -1.833895838873e-06, -1.101410904527e-07, 1.055290392507e-07, 4.571503994962e-09, -3.78533494274e-09, -9.790055352736e-11, 7.555390953944e-11, 8.232369203414e-13, -6.350879312296e-13),
    22: (0.0, 1.256464094061e-18, 0.006176117839635, -0.001923238003894, 0.0008291783934328, 0.0001922483329714, -0.0002463446035635, 3.792877511567e-06, 2.562245053794e-05, -1.27716691014e-06, -1.617348568267e-06, 6.271410106051e-08, 7.104172082428e-08, -1.053113092945e-09, -2.136018176847e-09, -1.83629693993e-12, 3.828470812865e-11, 1.546312366102e-13, -2.987391910178e-13),
}  # fmt: skip


def rows(d24, d27, d40):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-6.8855, 1.1207, 1.53158),  # 1
        (-116.6671, 0.8436, None),
        (9.6495, 0.3602, 1.7725),
        (4.8145, 0.9983, None),
        (7.2425, 0.2502, 1.84666),  # 5
        (3.6787, 1.0012, None),
        (6.6646, 0.2201, 1.7725),
        (2.905, 3.4082, None),
        (-4.0598, 1.3636, 1.48749),
        (-13.5331, 0.0821, None),  # 10
        (-9.7629, 1.492, 1.51742),
        (-6.3859, 0.448, None),
        (17.7308, 0.9969, 1.80518),
        (-63.0826, 0.7237, None),
        (0.0, 0.964, 1.7725),  # 15
        (-11.8063, 8.7657, None),
        (7.5722, 2.5109, 1.497),
        (-7.5722, 0.2602, 1.84666),
        (5.9857, 3.2424, 1.59282),
        (-8.6865, 0.7441, None),  # 20
        (-14.2751, 0.8005, 1.51633),
        (-9.4643, 5.2866, None),
        (12.8331, 1.6965, 1.84666),
        (-2161.283, d24, None),
        (10.758, 0.2001, 1.84666),  # 25
        (4.8489, 1.5972, 1.8061),
        (-41.826, d27, None),
        (-69.1947, 0.1801, 1.84666),
        (4.1228, 0.9922, 1.51633),
        (0.0, 0.9241, None),  # 30
        (0.0, 0.1205, None),
        (9.3787, 0.6609, 1.80518),
        (-14.7696, 2.8534, None),
        (-5.0032, 0.5421, 1.713),
        (-3.7019, 0.5905, None),  # 35
        (-3.142, 0.2001, 1.79952),
        (6.6287, 1.3838, 1.497),
        (-7.2179, 0.1853, None),
        (27.1496, 1.639, 1.497),
        (-4.7038, d40, None),  # 40
        (53.6276, 1.0001, 1.84666),
        (-19.7826, 2.5705, None),
        (0.0, 4.6031, 1.51633),
        (0.0, 0.6004, 1.48749),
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
