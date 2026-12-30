"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.86 to 5.6. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.20248, 15.97893, 4.58818, 0.52496),
    2: (2.19998, 7.00128, 9.56564, 0.524987),
    3: (4.12497, 1.95069, 19.17128, 0.525123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00015038, 7.2147e-06, -2.3269e-07, 3.9491e-09),
    3: (0.975, -4.715e-05, 0.0, 0.0, 0.0),
    6: (-0.4738, -6.1498e-05, 0.0, 0.0, 0.0),
    13: (1.3783, -0.00010951, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (62.0, 1.1, 1.8208),  # 1
        (4.7815, 2.65, None),
        (11.2971, 1.75, 1.9068),
        (29.0165, d4, None),
        (0.0, 0.4, None),  # 5
        (6.4216, 1.6, 1.6935),
        (-5052.7279, 0.2, None),
        (6.7233, 1.7, 1.755),
        (-22.5427, 0.6, 1.90366),
        (4.0622, 0.85, None),  # 10
        (29.5119, 1.3, 1.48749),
        (-14.2888, d12, None),
        (12.2074, 1.7, 1.49782),
        (-447.5037, 3.2938, None),
        (0.0, 0.5, 1.5168),  # 15
        (0.0, d16, None),  # 16
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=38.65)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
