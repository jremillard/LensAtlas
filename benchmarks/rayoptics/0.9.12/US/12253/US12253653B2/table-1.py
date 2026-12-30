"""Wide-angle lens, 4 elements, 1.99 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.904545

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-32.95, 0.36906, 0.45495, -6.3045, 31.072, -86.933, 148.58, -153.0, 87.366, -21.32),
    3: (-24.753, 1.1901, -3.5429, 55.772, -695.78, 5581.6, -27385.0, 80307.0, -128160.0, 84623.0),
    5: (35.607, 0.34399, -5.9408, 141.71, -2095.8, 19320.0, -110630.0, 381290.0, -721130.0, 571510.0),
    6: (-39.553, 0.31155, -4.9562, 17.092, -37.239, 54.702, -53.684, 33.829, -12.447, 2.0509),
    7: (-3.4565, 0.31521, -3.016, 9.6873, -19.405, 25.188, -21.122, 11.04, -3.2665, 0.4169),
    8: (-3.6373, 0.46602, -1.5687, 3.5642, -6.1203, 6.9834, -5.0566, 2.2338, -0.54892, 0.05753),
    9: (3.9678, 0.085666, -1.2274, 1.9859, -2.4342, 2.3379, -1.5072, 0.58754, -0.12389, 0.010805),
    10: (-5.3775, -0.096837, -0.22544, 0.41781, -0.36318, 0.18959, -0.061798, 0.012318, -0.0013763, 6.6193e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.676, None),  # 1
    (2.628, 0.478, 1.67),
    (1.752, 0.198, None),
    (0.0, -0.002, None),  # 4: stop
    (5.303, 1.458, 1.5444),  # 5
    (2.277, 0.023, None),
    (1.144, 1.092, 1.5444),
    (-0.845, 0.13, None),
    (5.064, 0.573, 1.67),
    (0.85, 0.443, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.268, None),  # 12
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
lens = build(ROWS, angle=48.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
