"""Zoom lens, 19 elements, 12.4801 to 240.0022 mm, f/3.64042 to 6.5529. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d27, d29, d33, d35
    1: (3.4282, 0.45, 26.289, 10.7267, 1.5985, 9.9609, 0.4499, 13.709049),
    2: (9.56683, 31.3121, 4.8992, 1.504, 8.2555, 10.1444, 10.9193, 13.720935),
    3: (36.6253, 65.8955, 0.9999, 1.5, 1.6011, 14.5932, 39.7302, 13.744587),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.31872e-05, -1.60235e-07, -1.01682e-09, 7.24155e-12),
    9: (0.0, -7.53265e-06, -2.33663e-07, 0.0, 0.0),
    17: (0.0, 5.41837e-05, 5.53098e-08, 8.28082e-11, -3.39798e-13),
    23: (0.0, -2.79144e-05, -8.65744e-09, 0.0, 0.0),
    29: (0.0, -3.35207e-05, 2.37928e-08, -5.65197e-09, 4.49193e-11),
}  # fmt: skip


def rows(d5, d13, d14, d27, d29, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (98.2581, 1.8, 1.69895),  # 1
        (59.6684, 6.5619, 1.437),
        (-497.6318, 0.2, None),
        (62.4883, 3.9098, 1.59282),
        (193.2386, d5, None),  # 5
        (57.7597, 1.0, 1.883),
        (12.2772, 7.4404, None),
        (-29.3852, 1.0, 1.80998),
        (101.0025, 0.2, None),
        (51.1001, 3.2238, 1.92286),  # 10
        (-33.5388, 1.4647, None),
        (-17.8281, 0.7, 1.8042),
        (-37.0581, d13, None),
        (0.0, d14, None),
        (17.5894, 6.0061, 1.59551),  # 15
        (-409.1821, 0.8, 1.80998),
        (0.0, 1.4906, None),
        (57.2535, 2.8751, 1.497),
        (-24.4304, 0.1187, None),
        (-114.5559, 0.6, 1.90366),  # 20
        (14.85, 2.1499, 1.51823),
        (36.7093, 0.5187, None),
        (22.3706, 4.8165, 1.525),
        (-15.2986, 0.6, 1.60342),
        (-32.6994, 1.2939, None),  # 25
        (-570.9745, 1.8154, 1.51742),
        (-26.9101, d27, None),
        (71.8805, 0.6, 1.55332),
        (11.9181, d29, None),
        (-17.1198, 0.6, 1.72916),  # 30
        (-39.9554, 0.2, None),
        (42.9464, 1.8298, 1.90366),
        (-1119.3722, d33, None),
        (369.3224, 1.3398, 1.48749),
        (-136.0881, d35, None),  # 35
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
lens = build(table, epd=epd, angle=44.0328)
out["ih"] = chief_ray_height(lens)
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
