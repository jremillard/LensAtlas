"""Wide-angle lens, 6 elements, 1.56 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.313478, -0.301613, 0.283915, -0.182117, 0.0698015, -0.0126722, 0.0),
    2: (0.0, 0.378699, -0.0594951, -0.022136, 0.344698, -0.022454, -0.248612, 0.0),
    3: (0.0, -0.167141, 0.131118, -0.982811, 2.4122, -1.53882, 0.0, 0.0),
    4: (0.0, -0.00516722, 0.0745692, 1.90457, -7.84376, 27.3879, 0.0, 0.0),
    5: (-3.631, -0.00486048, 0.328893, -6.11308, 37.8288, -114.178, 118.489, 0.0),
    6: (3.826, -0.294701, 0.81526, -4.0518, 10.7136, -15.5294, 7.74111, 0.0),
    7: (0.0, -0.796991, 1.20696, -3.90947, 7.59195, -10.7881, 5.91625, 0.0),
    8: (-28.99, -0.255058, 0.220961, 0.169739, -0.707158, 0.57898, -0.144867, 0.0),
    9: (99.0, 0.128419, -0.605444, 1.78292, -2.4909, 1.7499, -0.483609, 0.0),
    10: (-0.7392, 0.829392, -1.94199, 4.01154, -5.1301, 3.62857, -1.00064, 0.0),
    11: (0.0, -0.403896, 0.0732711, 0.251389, -0.413592, 0.229599, -0.0429139, 0.000224207),
    12: (-4.516, -0.232641, 0.200682, -0.132084, 0.0523083, -0.0122355, 0.00152811, -7.66512e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-26.682, 0.277, 1.544),  # 1
    (1.615, 0.435, None),
    (1.281, 0.28, 1.661),
    (1.435, 0.163, None),
    (2.412, 0.495, 1.544),  # 5
    (-1.531, 0.166, None),
    (11.407, 0.261, 1.661),
    (2.481, 0.102, None),
    (-10.142, 0.79, 1.544),
    (-0.658, 0.059, None),  # 10
    (1.82, 0.426, 1.639),
    (0.619, 0.321, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.489, None),  # 14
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
