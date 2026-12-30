"""Camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.725658, -0.00183166, 0.0, 1.65603e-06, 1.26256e-07, -1.16131e-09, -7.85177e-11, -1.65031e-12, -2.58014e-14, -3.56798e-16),
    7: (-0.0290324, -0.00822825, 0.0, 2.11074e-06, 1.16238e-07, -5.37651e-09, -1.89416e-10, -4.04697e-12, -7.18433e-14, -1.15012e-15),
    8: (-1.31094, 0.00370784, 0.0, -5.84832e-06, -9.85714e-08, -2.50923e-09, -2.16196e-11, -6.97822e-12, 6.37312e-14, 8.77321e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.201, 8.34, 1.60311),  # 1
    (52.395, 3.4, None),
    (-84.495, 2.04, 1.84666),
    (54.121, 3.06, None),
    (46.243, 7.49, 1.63636),  # 5
    (-54.233, 27.48, None),
    (-17.268, 2.72, 1.492),
    (-18.407, 39.77, None),  # 8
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
                coefs=[0.0, *terms],  # starts with r^1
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
