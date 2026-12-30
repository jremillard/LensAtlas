"""Wide-angle lens, 5 elements, 3.12 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2325862, -0.2513251, 0.5574211, -1.013013, 1.168958, -0.8018291, 0.2778602, -0.03591368, 0.0),
    2: (0.0, 0.3623732, 0.483469, -6.726708, 40.9661, -141.9207, 296.0142, -364.3902, 241.1476, -65.8951),
    4: (0.0, 0.0425553, 0.1685821, -2.420891, 15.14657, -59.67941, 145.8621, -220.658, 188.7798, -70.51571),
    5: (3.352432, 0.02727508, -0.0808516, -0.2486008, 3.566336, -14.1881, 27.1648, -28.17735, 15.19842, -3.323277),
    6: (0.0, -0.04321598, -0.2004599, 1.245619, -3.816831, 6.71057, -6.85922, 3.217351, 0.1353103, -0.4431477),
    7: (0.0, -0.02631253, -0.08695072, 0.6359088, -2.271959, 5.339424, -7.868807, 6.957355, -3.388052, 0.7048022),
    8: (6.459315, 0.02191976, 0.1846987, -1.126066, 3.548046, -7.049203, 8.88011, -6.803972, 2.896992, -0.5284937),
    9: (-2.161948, 0.08631297, -0.3566491, 0.5894754, -0.6434634, 0.4439033, -0.1856635, 0.04262029, -0.003966757, -4e-05),
    10: (-1.0, 0.1072455, -0.2393029, 0.334921, -0.3791901, 0.2717923, -0.1224967, 0.03333358, -0.004907366, 0.0002958057),
    11: (-1.0, 0.1014908, -0.08507572, 0.00588016, 0.01703467, -0.009021905, 0.002218628, -0.000300969, 2.179721e-05, -6.629573e-07),
    12: (0.0, 0.00160662, -0.1709663, 0.1657906, -0.07560831, 0.02019699, -0.00335231, 0.0003422422, -1.976054e-05, 4.950699e-07),
    13: (-1.999515, -0.1933624, 0.09178584, -0.02856878, 0.006206038, -0.0009575844, 0.0001029937, -7.342835e-06, 3.104657e-07, -5.819162e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.2353, 0.3275, 1.535),  # 1
    (3.6473, 0.4406, None),
    (0.0, -0.0159, None),
    (5.3142, 0.6582, 1.544),
    (-2.0154, 0.025, None),  # 5
    (7.9402, 0.3, 1.671),
    (4.2063, 0.3461, None),
    (-3.9091, 1.5399, 1.535),
    (-1.1129, 0.02, None),
    (0.0, 0.48, 1.671),  # 10
    (0.0, 0.2074, None),
    (52.8029, 0.595, 1.639),
    (1.4084, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.366, None),  # 15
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
