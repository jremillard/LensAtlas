"""Camera lens, 9 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, -0.9081288, 0.1290644),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.171, 0.066, 1.623),  # 1
    (0.783, 0.194, None),
    (2.351, 0.102, 1.617),
    (1.426, 0.293, None),
    (1.253, 0.539, 1.713),  # 5
    (-0.795, 0.066, 1.749),
    (-1.688, 0.002, None),
    (0.777, 0.173, 1.731),
    (0.916, 0.216, None),
    (-4.71, 0.05, 1.461),  # 10
    (0.968, 0.167, None),
    (-1.31, 0.05, 1.847),
    (1.31, 0.2, 1.788),
    (-0.979, 0.002, None),
    (6.916, 0.11, 1.788),  # 15
    (-1.6943, 0.98739, None),  # 16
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
