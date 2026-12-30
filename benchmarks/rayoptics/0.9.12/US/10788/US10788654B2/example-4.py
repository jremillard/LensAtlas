"""Projection zoom lens with an image inside, 23 elements, 1 to 2 mm, f/2 to 2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.05  # no value depends on it

POSITIONS = {  # d20, d28, d30, d38, d41
    1: (5.83, 9.58, 0.11, 3.36, 0.35),
    2: (5.92, 4.18, 1.76, 2.06, 5.31),
    3: (6.51, 1.11, 2.06, 0.11, 9.43),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.893604627, -0.0134363807423, 0.04404853706589, -0.01154027732657, -0.0009170483211122, 0.0009007278233371, -7.677620871129e-05, -3.202214336242e-05, 6.405826593632e-06, 3.981034550651e-07, -1.986513201119e-07, 6.230686419004e-09, 3.000405214396e-09, -2.617275013908e-10, -1.888718327827e-11, 3.098585504705e-12, -1.569440566746e-14, -1.294187648598e-14, 5.069745537179e-16),
    2: (-0.746607869, -0.006616756051408, 0.0245477460385, -0.0005876686387602, -0.002857577450931, 0.000458961744623, 0.0001088112298851, -2.555870329397e-05, -3.241787065909e-06, 9.802884036618e-07, 4.758483243808e-08, -2.215693536038e-08, -3.297668558656e-10, 3.393360025059e-10, -5.63216331485e-12, -2.817629651222e-12, 1.01203103278e-13, 1.101225978838e-14, -5.843877705079e-16),
    17: (0.0, -0.004913088136835, 0.01534266618541, -0.006826647030159, -4.083648962235e-05, 0.00285456491227, -0.001238115424635, -0.0002785279841798, 0.0002822971751874, -2.304296543986e-06, -3.597203507627e-05, 4.52275734759e-06, 2.542073836338e-06, -5.363245197659e-07, -8.461212386774e-08, 2.712164273279e-08, 3.557385698069e-10, -5.172470451107e-10, 3.112009760899e-11),
    18: (0.0, 0.0005335729105939, 0.003933814228362, 0.009368239257039, -0.00869910268693, 0.002921958230122, 0.001311524596758, -0.001434691215384, 0.0002258891667058, 0.0002049571706098, -9.076727784688e-05, -4.264526368601e-06, 9.755812642149e-06, -1.349136350358e-06, -3.812510831578e-07, 1.105564549327e-07, 6.731534720225e-11, -2.524872094653e-09, 2.175532973118e-10),
}  # fmt: skip


def rows(d20, d28, d30, d38, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-3.0232, 1.0002, 1.53158),  # 1
        (-4.7216, 0.7498, None),
        (17.5245, 0.3002, 1.60311),
        (3.4909, 0.9762, None),
        (5.5623, 0.3003, 1.58913),  # 5
        (2.6059, 1.5789, None),
        (-13.8936, 2.2232, 1.804),
        (-9.5745, 2.0906, None),
        (-13.8207, 2.6678, 1.80809),
        (-5.5762, 1.3187, None),  # 10
        (10.9204, 2.0769, 1.43875),
        (-4.9269, 0.2447, 1.84666),
        (-7.0438, 0.0444, None),
        (31.7294, 0.2446, 1.84666),
        (4.739, 2.735, 1.497),  # 15
        (-8.0819, 0.5898, None),
        (-5.1586, 1.2229, 1.51007),
        (-4.2232, 3.3524, None),
        (7.9886, 2.1563, 1.72916),
        (46.4616, d20, None),  # 20
        (-5.8619, 0.474, 1.51742),
        (19.982, 1.0714, None),
        (-23.9155, 3.3346, 1.7552),
        (-7.4105, 0.0444, None),
        (8.4326, 2.182, 1.804),  # 25
        (37.1383, 0.4804, None),
        (-76.1032, 0.3335, 1.5168),
        (8.1542, d28, None),
        (18.0995, 0.7246, 1.755),
        (-26.6593, d30, None),  # 30
        (4.7507, 1.2237, 1.7725),
        (-12.9648, 0.2247, 1.62588),
        (3.2154, 1.9973, None),
        (0.0, 0.6671, None),
        (-3.1808, 0.2223, 1.85478),  # 35
        (-35.4095, 0.0445, None),
        (-77.6237, 0.9274, 1.59282),
        (-3.7088, d38, None),
        (17.4651, 1.7735, 1.43875),
        (-4.7181, 0.2689, 1.5168),  # 40
        (-8.7731, d41, None),
        (13.9313, 1.1705, 1.89286),
        (-60.5099, 2.2231, None),
        (0.0, 5.5579, 1.51633),
        (0.0, 0.1112, None),  # 45
        (0.0, 0.6669, 1.48749),
        (0.0, 0.4113, None),  # 47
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
