"""Camera lens, 6 elements, 13.82 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.69  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (0.0, 0.00483637, -0.0107563, 0.0112736, -0.0105029, 0.00429894, -0.000635129, 0.0, 0.0),
    8: (0.0, -0.00256213, 0.0073084, -0.00486845, -0.000456636, 0.000705515, -9.60399e-05, 0.0, 0.0),
    9: (1.46022, -0.0155185, 0.0350415, -0.0127191, 0.000252119, 0.00082429, -0.000167257, 0.0, 2.35759e-06),
    10: (-1.25577, -0.00398973, 0.0162098, -0.00868766, 0.00187296, -0.000176229, 5.42303e-06, 0.0, -2.12988e-08),
    11: (-14.4696, 0.00344333, 0.00750341, -0.00675667, 0.001221, 0.000170998, -8.39694e-05, 1.04779e-05, -4.5857e-07),
    12: (-12.0114, 0.0023035, -0.00825372, 0.00776429, -0.0047719, 0.00158451, -0.000289053, 2.76387e-05, -1.08364e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.26, 0.86, 1.72916),  # 1
    (10.445, 0.67, None),
    (0.0, 0.9, None),
    (6.769, 1.21, 1.90043),
    (-17.277, 0.5, 1.74077),  # 5
    (5.222, 1.38, None),
    (-17.501, 0.71, 1.6356),
    (-102.984, 1.65, None),
    (-6.645, 1.3, 1.6356),
    (-6.698, 0.36, None),  # 10
    (5.559, 1.95, 1.535),
    (7.159, 4.830004, None),  # 12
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
print(json.dumps(out))
