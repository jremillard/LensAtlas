"""Camera lens, 11 elements, 45.426 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    16: (0.0, -1.9188974e-06, -2.0138915e-07, 2.3397334e-08, 6.6841292e-10, -1.0064739e-10, -5.2934958e-13, 1.8523759e-13, -1.0287849e-16, -1.1396272e-16),
    17: (0.0, 9.1742045e-06, -7.5344617e-07, 8.2589798e-08, -2.4229216e-09, -1.4929255e-10, 1.4997132e-11, -2.5550288e-13, -1.4624103e-14, 5.0254606e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (416.72013, 1.8, 1.59551),  # 1
    (24.39567, 6.032, None),
    (86.32238, 1.6, 1.497),
    (28.86838, 0.819, None),
    (28.79568, 5.925, 1.8515),  # 5
    (84.70214, 8.003, None),
    (27.04352, 8.376, 1.6516),
    (-172.3596, 3.123, None),
    (-741.0314, 7.5, 1.497),
    (-14.73849, 1.01, 1.51742),  # 10
    (-253.76738, 4.151, None),
    (0.0, 8.294, None),
    (-14.59602, 1.1, 1.69895),
    (108.99296, 5.408, 1.497),
    (-29.20712, 0.15, None),  # 15
    (134.31087, 8.157, 1.8208),
    (-27.65827, 1.993, None),
    (-49.74308, 4.552, 1.9165),
    (-29.39529, 1.047, None),
    (-26.39569, 1.5, 1.58144),  # 20
    (-365.85902, 25.0, None),
    (0.0, 3.2, 1.5168),
    (0.0, 1.344, None),  # 23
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
