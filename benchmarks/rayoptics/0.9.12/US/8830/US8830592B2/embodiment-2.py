"""Zoom lens, 12 elements, 16.48 to 29.1 mm, f/4.67 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # entrance pupil diameter, d7, d21
    1: (3.52891, 22.83725, 38.28354),
    2: (4.45269, 7.48076, 49.811043),
    3: (4.94898, 1.5827, 57.628904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.03, 2.51696e-06, 1.97213e-09, 9.53579e-13, -4.10542e-15, 0.0),
    2: (-0.699, -5.11743e-06, 2.38317e-08, -4.7756e-10, 3.04666e-12, -4.34e-15),
}  # fmt: skip


def rows(d7, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (27.6095, 2.0, 1.744429),  # 1
        (10.4613, 13.413, None),
        (-91.8404, 2.0, 1.816),
        (20.9975, 5.0, 1.60342),
        (46.4047, 2.0, None),  # 5
        (34.9634, 4.5, 1.71736),
        (-145.3428, d7, None),
        (43.3884, 1.0, 1.788),
        (16.6939, 3.0, 1.49782),
        (-179.2154, 6.00001, None),  # 10
        (0.0, 0.7, None),
        (18.7726, 3.0, 1.5168),
        (-48.4517, 5.4164, None),
        (-24.9329, 6.0, 1.755),
        (-43.6855, 2.0, None),  # 15
        (-60.8893, 1.0, 1.755),
        (18.0968, 5.0, 1.51823),
        (-17.6009, 0.1, None),
        (312.1189, 5.5, 1.49782),
        (-12.3197, 1.0, 1.83481),  # 20
        (-39.7672, d21, None),  # 21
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
lens = build(table, epd=epd, angle=53.47)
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
