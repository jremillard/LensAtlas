"""Camera lens, 13 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    22: (-1.0, 0.1045481, -0.003482251),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.222, 0.188, 1.623),  # 1
    (1.723, 0.788, None),
    (3.316, 0.122, 1.691),
    (1.592, 0.706, None),
    (12.37, 0.311, 1.785),  # 5
    (-10.26, 0.061, None),
    (2.505, 0.093, 1.713),
    (1.32, 0.502, None),
    (3.437, 0.751, 1.713),
    (-1.32, 0.263, 1.548),  # 10
    (-3.998, 0.007, None),
    (1.349, 0.047, 1.788),
    (0.507, 0.231, None),
    (1.76, 0.383, 1.785),
    (-6.958, 0.056, None),  # 15
    (0.0, 0.052, 1.522),
    (0.0, 0.043, None),
    (-16.74, 0.176, 1.465),
    (-0.706, 0.115, None),
    (-1.339, 0.469, 1.785),  # 20
    (2.469, 0.001, 1.51),
    (2.701, 0.068, None),
    (-3.487, 0.142, 1.465),
    (-0.87, 0.003, None),
    (-4.205, 0.165, 1.465),  # 25
    (-1.049, 2.334, None),  # 26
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
