"""Wide-angle lens, 4 elements, 2.13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.528326

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.1958, 0.063257, -0.026301, 0.0067312, -0.00093218, 5.2983e-05, 0.0),
    2: (-26.8144, 0.040653, -0.029695, 0.01273, -0.0030652, 0.00037728, -1.7992e-05),
    4: (20.3667, -0.084259, -0.45761, 1.8444, -4.1777, 4.8146, -2.2954),
    5: (0.0, 0.041887, -0.22822, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.42477, -0.6017, 0.63585, -0.49393, 0.20314, -0.03135),
    7: (-2.1632, 0.13979, -0.37441, 0.51673, -0.32174, 0.094214, -0.010195),
    8: (-1.8868, -0.31395, 0.134, -0.054149, 0.018009, -0.0030483, 0.00018764),
    9: (-3.0908, -0.16191, 0.063041, -0.018531, 0.0033692, -0.00037879, 2.44e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.2344, 0.5077, 1.64),  # 1
    (-3.4064, 0.6866, None),
    (0.0, 0.282, None),
    (23.879, 0.6227, 1.55),
    (-7.5563, 0.238, None),  # 5
    (-2.6138, 0.6585, 1.55),
    (-0.7911, 0.05, None),
    (1.0171, 0.3861, 1.67),
    (0.5717, 0.4853, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.673, None),  # 11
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
lens = build(ROWS, angle=48.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
