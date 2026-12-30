"""Endoscope objective, 8 elements, 1 mm, f/3.635. RayOptics 0.9.12.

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
EPD = 0.275103

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.23517, 0.1999, -0.16297, 0.043056),
    16: (-5.301, 0.0, -0.012093, 0.0066784, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3277, 1.8061),  # 1
    (0.5828, 0.7138, None),
    (-3.7267, 0.3642, 1.84666),
    (-1.2734, 0.0364, None),
    (0.0, 0.1092, None),  # 5
    (-1.8059, 0.1821, 1.84666),
    (1.557, 0.6336, 1.51633),
    (-1.2178, 0.0728, None),
    (6.2187, 0.5462, 1.6968),
    (-1.8999, 0.0728, None),  # 10
    (0.0, 1.0925, 1.52),
    (0.0, 0.2986, None),
    (-2.2076, 0.2185, 1.84666),
    (43.3086, 0.4224, 1.51633),
    (-2.5432, 0.3038, None),  # 15
    (2.3477, 0.6191, 1.7725),
    (0.0, 1.0925, 1.54814),
    (0.0, 0.2913, 1.51633),
    (0.0, -0.08551096, None),  # 19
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
                coefs=[*terms],  # starts with r^2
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
lens = build(ROWS, angle=56.801)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
