"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d7, d12, d16, d21
    1: (5.13889, 31.038, 3.796, 13.866, 37.818827),
    2: (7.56522, 9.04, 9.136, 8.526, 53.647705),
    3: (9.05085, 1.468, 12.904, 4.757, 72.797038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.4102, -2.5862e-06, -2.9897e-08, 1.2079e-10, -5.2684e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (100.2745, 1.8, 1.5168),  # 1
        (15.5, 0.15, 1.55389),
        (13.2795, 9.0, None),
        (-156.555, 1.5, 1.5168),
        (32.0305, 0.5, None),  # 5
        (25.4347, 3.0, 1.755199),
        (56.1425, d7, None),
        (28.5221, 1.0, 1.784723),
        (15.8457, 3.2, 1.51742),
        (-92.5316, 3.951, None),  # 10
        (27.3382, 1.8, 1.518601),
        (-1019.58, d12, None),
        (0.0, 1.0, None),
        (-45.4911, 2.5, 1.85026),
        (-11.81, 1.0, 1.794997),  # 15
        (65.4532, d16, None),
        (-201.478, 2.5, 1.49782),
        (-24.2776, 0.1, None),
        (52.9747, 5.8, 1.5168),
        (-17.3379, 1.0, 1.80384),  # 20
        (-57.0853, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
