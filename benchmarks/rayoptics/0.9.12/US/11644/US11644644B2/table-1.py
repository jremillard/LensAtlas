"""Miniature camera lens, 3 elements, 1.939 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 0.791429

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (1.2587, -0.78215, 19.663, -338.43, 3286.2, -19280.0, 69534.0, -150500.0, 179010.0, -89776.0),
    3: (70.634, -0.85688, 26.916, -584.88, 8027.3, -71243.0, 410810.0, -1486900.0, 3057800.0, -2709000.0),
    5: (-2.4859, -0.40915, 1.9288, -62.157, 560.35, -2928.2, 9437.1, -17644.0, 17571.0, -7444.1),
    6: (-2.2686, 0.08996, -10.761, 104.89, -657.53, 2622.4, -6588.4, 10022.0, -8328.1, 2877.7),
    7: (-2.3923, -1.068, 1.3857, -1.0792, 0.74759, -0.76779, 0.77212, -0.47724, 0.15399, -0.020039),
    8: (-3.2972, -0.66758, 1.0667, -1.3526, 1.344, -1.0078, 0.53199, -0.18148, 0.035288, -0.0029379),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.424, None),  # 1
    (2.308, 0.405, 1.5444),
    (-4.566, 0.019, None),
    (0.0, 0.601, None),  # 4: stop
    (-1.048, 0.503, 1.5444),  # 5
    (-0.536, 0.1, None),
    (0.899, 0.239, 1.64),
    (0.465, 0.624, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.182, None),  # 10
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
lens = build(ROWS, angle=41.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
