"""Wide-angle lens, 6 elements, 2.29 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.928194

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (48.4136, 0.036648, -0.01142, 0.0024459, -0.00036015, 3.4882e-05, -1.9916e-06, 5.0634e-08),
    2: (-0.9064, 0.05756, -0.0043207, 0.0029357, -0.011083, 0.0083687, -0.0027774, 0.00033477),
    3: (1.5701, -0.025488, 0.0039815, -0.022218, 0.022837, -0.013766, 0.004339, -0.00051695),
    4: (78.3389, -0.048753, 0.027327, 0.035053, -0.082758, 0.08083, 0.044334, -0.050192),
    6: (1.6406, -0.048903, 0.11787, -0.53847, 1.8671, -3.7221, 3.9164, -1.6643),
    7: (-22.4277, -0.17489, -0.13541, 0.685, -1.7048, 2.6892, -2.3072, 0.84095),
    8: (-23.5058, -0.2691, -0.30374, 1.0561, -2.0244, 2.9032, -2.4448, 0.84417),
    9: (-80.0, 0.037238, -0.60207, 1.2622, -1.2869, 0.77502, -0.26672, 0.04063),
    10: (-80.0, 0.10823, -0.56014, 1.0285, -1.0275, 0.59355, -0.18701, 0.024996),
    11: (1.5013, -0.072099, 0.10239, -0.09726, 0.058491, -0.020926, 0.0037068, -0.00016582),
    12: (-5.8927, -0.052145, -0.075267, 0.0596, -0.028112, 0.0076559, -0.0010233, 5.1371e-05),
    13: (-2.1212, -0.10884, 0.037677, -0.0090734, 0.0014607, -0.00015076, 8.9319e-06, -2.3499e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-23.2536, 0.6673, 1.54),  # 1
    (1.9314, 1.1113, None),
    (4.4042, 1.5621, 1.65),
    (10.2825, 0.1936, None),
    (0.0, -0.0927, None),  # 5
    (2.0467, 0.8786, 1.55),
    (-3.3915, 0.1777, None),
    (-3.4929, 0.3978, 1.67),
    (-87.9765, 0.038, None),
    (21.4894, 0.9356, 1.55),  # 10
    (-3.0188, 0.7038, None),
    (1.4886, 0.5923, 1.54),
    (1.0991, 0.7247, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4, None),  # 15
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
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
