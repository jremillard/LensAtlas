"""Phone camera lens of three plastic lenses, 3.7 mm, f/2.4, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (0.02, -0.049246, 0.11392, -0.11337, -0.16626, 0.038702, 0.25209, 0.0070395, -0.22697),
    3: (0.1846, 0.025741, -0.088401, -0.0176, -0.048302, 0.0037208, 0.06945, 0.0029505, -0.043145),
    4: (-0.945453, 0.22887, -0.013251, -0.12624, 0.31404, 0.001561, -0.17394, 0.0067735, 0.04017),
    5: (-6.2765, -0.034282, -0.14959, 0.050785, 0.16916, -0.0074048, -0.051967, 0.00047591, 0.005103),
    6: (-0.7168, -0.087033, -0.0058109, -0.05242, 0.026423, 0.017786, -0.0052699, -0.0075829, 0.0025964),
    7: (-0.85823, -0.046906, -0.13795, 0.061816, 0.022317, -0.014424, -0.0055949, 0.0042663, -0.00073668),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1261, None),  # 1
    (2.8643, 1.1161, 1.5311),
    (-2.3739, 0.6184, None),
    (-0.6599, 0.6822, 1.5836),
    (-1.1365, 0.1136, None),  # 5
    (1.7287, 0.8598, 1.5311),
    (1.9151, 1.1529, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.3393, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
