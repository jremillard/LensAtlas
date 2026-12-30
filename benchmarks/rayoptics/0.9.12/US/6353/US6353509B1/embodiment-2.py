"""Wide-angle lens, 6 elements, f = 1, f/2.2, half field 31.3 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.9913748, -5.523954e-05, -4.624334e-09, -1.71362e-11, -8.91881e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.0451, 0.09854, 1.7725),  # 1
    (0.6894, 0.58741, None),
    (1.1719, 0.28196, 1.83481),
    (-2.2171, 0.14077, None),
    (0.0, 0.42231, None),  # 5
    (-0.6325, 0.08446, 1.84666),
    (2.6782, 0.01817, None),
    (18.4904, 0.22391, 1.7725),
    (-0.9993, 0.02815, None),
    (-9.4929, 0.26319, 1.713),  # 10
    (-1.1394, 0.15937, None),
    (1.6356, 0.26519, 1.49018),
    (0.0, 0.1, None),
    (0.0, 0.42347, 1.51633),
    (0.0, 0.53757, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
