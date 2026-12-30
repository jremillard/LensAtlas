"""Telephoto lens, 6 elements, 30.2572 mm, f/4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.4846

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.45851, 0.00016197, -1.3302e-05, 9.3018e-06, -2.5759e-06, 4.4664e-07, -4.8902e-08, 3.2784e-09, -1.2214e-10, 1.9039e-12),
    5: (-7.2969, 0.00010675, 1.7175e-08, 2.8333e-07, 2.7246e-08, 1.3522e-09, 3.4755e-11, -7.2615e-12, -8.811e-13, 2.4131e-13),
    6: (95.275, -0.00019204, 1.1886e-05, 1.8576e-07, 1.1572e-08, 1.4384e-09, 1.7096e-10, 1.8615e-11, 1.0129e-12, -8.8327e-14),
    7: (0.15026, -0.00054117, -3.3702e-06, -5.5843e-07, 3.7729e-08, 4.9881e-09, 2.9567e-10, -3.6637e-11, -1.1475e-11, -1.192e-12),
    8: (0.37259, -0.00040155, 1.3906e-05, -3.5388e-07, -9.3184e-08, -7.1301e-09, -3.7241e-10, 8.4723e-11, 2.0133e-11, 2.9317e-12),
    9: (-62.261, 8.0371e-06, 6.7874e-05, -1.6802e-06, -4.5978e-07, 1.5795e-08, 1.1918e-08, -1.5972e-09, 1.3615e-10, -1.4094e-11),
    10: (-0.14428, 3.1219e-07, 2.7201e-07, -1.2504e-07, -3.3656e-08, -6.1921e-09, -1.13e-09, -1.6761e-10, -3.7593e-11, -9.1302e-12),
    11: (0.42961, -0.00059891, 1.4246e-05, -3.1392e-06, -5.645e-07, -1.5658e-07, -3.6195e-08, 3.9954e-09, 1.3527e-09, 3.3116e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.5, 1.723),  # 1
    (0.0, 5.5, 1.723),
    (0.0, 3.0, None),
    (5.99, 2.018, 1.546),
    (-35.82, 0.1, None),  # 5
    (-73.8, 1.205, 1.646),
    (4.92, 1.725, None),
    (5.44, 1.797, 1.668),
    (-24.16, 0.12, None),
    (86.7, 0.509, 1.641),  # 10
    (5.1, 1.56, None),
    (0.0, 0.11, 1.519),
    (0.0, 18.668, None),  # 13
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=5.935)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
