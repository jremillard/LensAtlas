"""Camera lens, 10 elements, 35.863 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d9, d18
    1: (3.5863, 7.35193, 7.8648, 38.02972),
    2: (3.57578, 6.26188, 7.64679, 39.33778),
    3: (3.52656, 1.08512, 6.61144, 45.54988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (372.9935, -1.039e-05, -5.4216e-09, 3.2047e-11),
}  # fmt: skip


def rows(d5, d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (368.3548, 2.0, 1.804),  # 1
        (37.5033, 10.2832, None),
        (-451.8992, 15.85, 1.5168),
        (43.7784, 9.5, 1.816),
        (-104.9084, d5, None),  # 5
        (0.0, 0.0, None),
        (43.9953, 10.3, 1.882997),
        (-57.8881, 2.0, 1.71736),
        (68.4103, d9, None),
        (0.0, 6.0, None),  # 10
        (-29.9403, 3.0, 1.772499),
        (-25.3086, 2.3, 1.80518),
        (140.946, 2.0, None),
        (-303.1323, 2.5, 1.7433),
        (-1000.0, 4.0, 1.7481),  # 15
        (-55.7918, 0.1, None),
        (283.4488, 7.5, 1.7481),
        (-31.6703, d18, None),  # 18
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
lens = build(table, epd=epd, angle=31.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
