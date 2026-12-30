"""Zoom lens, 14 elements, 18.54 to 87.3015 mm, f/3.60532 to 5.76917. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d19, d23, d25
    1: (5.1424, 1.1925, 24.3053, 3.1, 16.2477, 15.347307),
    2: (7.80961, 14.4381, 11.0596, 7.4467, 11.901, 15.34749),
    3: (15.1324, 24.4978, 1.0, 12.5756, 6.7722, 15.346856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.7504e-06, -3.7827e-10, -2.13675e-12, 4.12655e-15),
    7: (0.0, 1.1195e-05, -1.53738e-08, 0.0, 0.0),
    15: (0.0, 5.64172e-05, 1.87513e-07, 0.0, 0.0),
    17: (0.0, -2.72386e-05, 7.50074e-08, 0.0, 0.0),
    25: (0.0, 2.37053e-05, -2.00013e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (40.6407, 1.2, 1.84666),  # 1
        (25.5193, 7.9763, 1.72916),
        (-815.0992, 0.1336, 1.5134),
        (-440.4508, d4, None),
        (-129.9191, 0.9, 1.91082),  # 5
        (13.7657, 3.4288, None),
        (-26.2007, 1.2, 1.694),
        (30.9268, 0.15, None),
        (24.7737, 2.1375, 1.94595),
        (1366.4206, d10, None),  # 10
        (14.8792, 2.9134, 1.6727),
        (74.1047, 0.1196, None),
        (20.1551, 0.6, 1.90366),
        (9.4277, 3.6198, 1.525),
        (175.1759, 1.6872, None),  # 15
        (0.0, 3.5, None),
        (25.3358, 3.1164, 1.5067),
        (-13.6243, 0.5, 1.80518),
        (-20.7221, d19, None),
        (27.3159, 0.6, 1.83481),  # 20
        (11.6977, 1.7868, None),
        (-34.8088, 0.6, 1.618),
        (74.3957, d23, None),
        (21.668, 6.2078, 1.525),
        (-56.9615, d25, None),  # 25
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
lens = build(table, epd=epd, angle=33.5092)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=14.7485)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.7416)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
