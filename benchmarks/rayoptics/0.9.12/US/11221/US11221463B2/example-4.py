"""Zoom lens, 14 elements, 8.16 to 25.1 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d7, d11, d21
    1: (2.0, 25.7, 24.17, 1.0),
    2: (3.50735, 8.88, 10.63, 14.5),
    3: (6.15196, 1.0, 3.16, 36.59),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.13045e-05, 1.44917e-09, -4.08669e-11),
    4: (-0.807, -3.51603e-05, -8.26694e-08, -1.63473e-12),
    13: (0.0, 1.56311e-06, 5.54635e-08, -2.04426e-13),
    14: (0.0, 5.55568e-05, 1.28892e-07, 3.47776e-10),
    22: (0.0, -2.5e-05, 4.77304e-09, 0.0),
    23: (0.0, 1.12361e-05, -1.3808e-08, 0.0),
}  # fmt: skip


def rows(d7, d11, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (141.44, 2.4, 1.62041),  # 1
        (19.413, 4.75, None),
        (23.802, 2.5, 1.7432),
        (11.339, 10.59, None),
        (-42.096, 1.8, 1.437),  # 5
        (32.639, 3.5, 1.90043),
        (553.332, d7, None),
        (40.29, 5.2, 1.51742),
        (-24.934, 0.79, 1.883),
        (-53.561, 2.48, 1.6727),  # 10
        (-66.276, d11, None),
        (0.0, 1.3, None),
        (15.943, 6.42, 1.497),
        (74.951, 1.34, None),
        (63.454, 4.46, 1.43875),  # 15
        (-35.059, 2.1, None),
        (-133.251, 0.9, 1.8061),
        (12.685, 3.51, 1.497),
        (39.061, 0.37, None),
        (74.973, 1.89, 1.54072),  # 20
        (-34.464, d21, None),
        (127.093, 4.8, 1.4971),
        (-24.428, 1.0, None),
        (-221.454, 1.5, 2.001),
        (132.974, 15.18, None),  # 25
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
lens = build(table, epd=epd, angle=57.755)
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
