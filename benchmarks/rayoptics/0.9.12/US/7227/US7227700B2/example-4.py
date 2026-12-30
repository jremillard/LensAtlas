"""Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.68 to 4.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d20
    1: (0.481999, 16.38732, 6.53918, 0.590001),
    2: (0.819998, 7.59421, 11.75799, 0.590008),
    3: (1.38, 2.50581, 20.40453, 0.590022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.794, 5.0072e-05, 4.0505e-07, -1.6178e-08, -8.3498e-10),
    8: (-0.5529, -5.9206e-05, -1.0147e-06, 1.2711e-07, -4.3646e-09),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (29.4589, 1.7, 1.75039),  # 1
        (6.1061, 3.6, None),
        (-29.9473, 1.1, 1.497),
        (8.159, 1.3445, None),
        (11.6574, 2.0, 1.85026),  # 5
        (95.5803, d6, None),
        (0.0, 0.4, None),
        (7.4179, 2.1, 1.58332),
        (-47.5145, 0.5, None),
        (9.5928, 2.5, 1.65844),  # 10
        (-11.8535, 0.8, 1.85026),
        (5.488, 0.8, None),
        (24.536, 1.7, 1.497),
        (-12.143, d14, None),
        (12.0, 2.1, 1.48749),  # 15
        (-161.0078, 1.1838, None),
        (0.0, 1.52, 1.5168),
        (0.0, 0.7, None),
        (0.0, 0.5, 1.5168),
        (0.0, d20, None),  # 20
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
lens = build(table, epd=epd, angle=39.27)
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
