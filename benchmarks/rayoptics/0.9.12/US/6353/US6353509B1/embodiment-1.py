"""Wide-angle lens, 6 elements, f = 1, f/2, half field 31 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.5783681, -6.038269e-05, -3.509827e-09, -1.522329e-11, -7.904167e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2799, 0.0975, 1.7725),  # 1
    (0.723, 0.55441, None),
    (1.1692, 0.29379, 1.83481),
    (-2.3587, 0.13928, None),
    (0.0, 0.41785, None),  # 5
    (-0.6203, 0.08357, 1.84666),
    (3.0773, 0.02152, None),
    (38.5701, 0.25215, 1.7725),
    (-0.9432, 0.02786, None),
    (-7.5568, 0.25186, 1.72916),  # 10
    (-1.1852, 0.15757, None),
    (1.6338, 0.26926, 1.49018),
    (0.0, 0.1, None),
    (0.0, 0.41785, 1.51633),
    (0.0, 0.54632, None),  # 15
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
