"""Wide-angle lens, 6 elements, 2.677 mm, f/2.2269. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (13.631, 0.215, -0.171, 0.153, -0.117, 0.067, -0.027, 0.007, -0.001, 0.0),
    2: (11.04, 0.213, 0.991, -7.012, 27.091, -64.708, 98.087, -91.582, 48.006, -10.877),
    3: (-6.002, -0.151, 2.603, -24.468, 142.72, -538.5, 1307.5, -1971.2, 1676.8, -614.6),
    4: (-1.475, -0.165, 1.159, -5.95, 18.813, -39.594, 54.631, -47.411, 23.447, -5.045),
    5: (3.691, -0.258, 0.961, -3.448, 8.543, -14.676, 16.951, -12.531, 5.342, -0.996),
    6: (-0.848, -0.207, 0.333, -0.562, 0.781, -0.887, 0.773, -0.467, 0.168, -0.027),
    7: (71.242, 0.023, -0.014, -0.034, 0.12, -0.207, 0.198, -0.106, 0.03, -0.003),
    8: (-0.739, 0.126, -0.478, 0.984, -1.266, 1.031, -0.533, 0.168, -0.029, 0.002),
    9: (-67.782, 0.129, -0.516, 0.856, -0.929, 0.662, -0.307, 0.087, -0.014, 0.001),
    10: (14.567, 0.067, -0.22, 0.224, -0.126, 0.044, -0.01, 0.001, 0.0, 0.0),
    11: (-7.904, -0.196, -0.017, 0.083, -0.044, 0.012, -0.002, 0.0, 0.0, 0.0),
    12: (-0.807, -0.328, 0.173, -0.072, 0.022, -0.005, 0.001, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.8748, 0.402, 1.5459),  # 1
    (3.4575, 0.6318, None),
    (4.1567, 1.0197, 1.5459),
    (-1.5164, 0.03, None),
    (4.3983, 0.35, 1.6795),  # 5
    (2.1659, 0.4057, None),
    (-11.5761, 0.9608, 1.5459),
    (-1.6883, 0.03, None),
    (9.0558, 0.39, 1.6461),
    (11.2342, 0.4906, None),  # 10
    (4.2457, 0.46, 1.6461),
    (1.3065, 0.2344, None),
    (0.0, 0.11, 1.5183),
    (0.0, 0.626, None),  # 14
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
