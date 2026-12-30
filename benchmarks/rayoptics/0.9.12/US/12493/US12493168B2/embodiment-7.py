"""Wide-angle lens, 7 elements, 1.85 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    5: (0.0, -0.0008215928, -3.363377e-05, 3.823184e-06, 2.365583e-07, -8.354685e-08, 6.926078e-09, -1.998235e-10, 0.0, 0.0, 0.0),
    6: (1.6441, 0.0003910284, -3.39941e-05, 4.855592e-06, 3.953207e-07, -1.593223e-07, 1.700951e-08, -7.972584e-10, 1.359777e-11, 0.0, 0.0),
    10: (-0.156064, 0.003437411, 0.001124424, -0.0008349833, 0.0005040991, -0.0001099144, 1.679475e-06, 2.992153e-06, 0.0, 0.0, 0.0),
    11: (98.9999, 0.0187592, -0.01208208, 0.006307817, -0.002225928, 0.0004966422, -4.96945e-05, 7.091591e-07, 0.0, 0.0, 0.0),
    12: (-11.6462, -0.03186297, 0.0107581, -0.01205607, 0.01143127, -0.005939267, 0.001605405, -0.0001779283, 0.0, 0.0, 0.0),
    13: (-0.16725, -0.0799096, 0.03903083, -0.03452452, 0.02446985, -0.009516006, 0.001326607, 0.0002453543, -8.86208e-05, 5.475187e-06, 0.0),
    14: (0.0, -0.02006448, 0.01301574, -0.01418738, 0.008685801, -0.002008169, -0.0002954399, 0.0002122782, -2.538101e-05, 0.0, 0.0),
    15: (0.0, -0.003898615, 0.0002073887, 0.001614821, -0.0003575251, -0.002401585, 0.00344404, -0.002231303, 0.0007936262, -0.0001522981, 1.25201e-05),
    17: (0.0, -0.03572648, 0.009154149, -0.0235606, 0.03244489, -0.02756702, 0.01499935, -0.005262838, 0.001152482, -0.0001433403, 7.729121e-06),
    18: (0.0, -0.01724397, -0.001668341, 0.002108079, -0.0008930643, 0.0002340978, -4.030026e-05, 4.46484e-06, -2.959913e-07, 9.824031e-09, -9.143854e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.409, 1.0, 1.804),  # 1
    (6.2715, 4.137, None),
    (35.539, 0.7, 1.729),
    (4.1608, 2.873, None),
    (-109.1432, 1.404, 1.614),  # 5
    (-9.1429, 0.1, None),
    (0.0, 8.077, 1.804),
    (0.0, 0.599, None),
    (0.0, -0.497, None),
    (2.7662, 0.966, 1.544),  # 10
    (-36.0995, 0.279, None),
    (4.493, 0.22, 1.669),
    (1.9988, 0.12, None),
    (2.9187, 0.877, 1.544),
    (-8.8822, 0.519, None),  # 15
    (0.0, 1.2, None),
    (-14.5052, 1.006, 1.587),
    (6.5649, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.517, None),  # 20
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
