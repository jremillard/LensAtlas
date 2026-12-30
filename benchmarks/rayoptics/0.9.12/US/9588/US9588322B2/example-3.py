"""Zoom lens, 7 elements, 5.25 to 24.9 mm, f/1.85 to 5.79. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d13, d15
    1: (2.83784, 19.857, 5.079, 3.0038),
    2: (3.37069, 7.2657, 13.9789, 2.4268),
    3: (4.30052, 1.63, 30.6294, 2.1991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8759, 8.50067e-05, 7.73935e-07, -3.00859e-08, 2.1261e-10),
    3: (-0.7096, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -5.48169e-05, 0.0, 0.0, 0.0),
    6: (-0.5771, 0.0, 2.07774e-08, -1.23835e-08, 3.32636e-10),
    7: (0.0, 4.45326e-05, -4.23707e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-208.871, 1.05, 1.7905),  # 1
        (6.2592, 3.3, None),
        (13.5388, 1.65, 2.00178),
        (25.5, d4, None),
        (0.0, 0.35, None),  # 5
        (8.1028, 2.55, 1.72903),
        (-131.054, 0.1, None),
        (9.72, 2.6, 1.7725),
        (-25.6683, 0.6, 2.001),
        (5.45, 1.0519, None),  # 10
        (23.65, 1.9, 1.65844),
        (-23.6356, 0.3, None),
        (0.0, d13, None),
        (24.7993, 1.95, 1.618),
        (-38.1072, d15, None),  # 15
        (0.0, 0.4, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.53, None),  # 19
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
lens = build(table, epd=epd, angle=44.955)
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
