"""Zoom lens, 10 elements, 5.46 to 52.49 mm, f/3.65 to 5.79. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d19, d23
    1: (1.49589, 0.95, 10.4246, 4.4, 3.6741, 0.590452),
    2: (4.26458, 13.2396, 1.7876, 3.8191, 9.6765, 0.672936),
    3: (9.06563, 21.5, 0.7, 14.6, 3.1145, 0.606138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0002564, -2.532e-06, 0.0, 0.0),
    7: (-0.3383, 0.00060956, 4.5135e-05, -1.2794e-06, 1.2452e-07),
    13: (-0.8502, -0.00043426, -2.927e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (45.3182, 0.9, 1.92286),  # 1
        (29.7434, 2.9, 1.49782),
        (-450.1867, 0.1, None),
        (21.8357, 2.3, 1.729157),
        (54.6834, d5, None),  # 5
        (50.116, 0.9, 1.85135),
        (5.3592, 2.8, None),
        (-16.5814, 0.7, 1.816),
        (15.7831, 0.4, None),
        (11.4902, 1.3, 1.94595),  # 10
        (141.4044, d11, None),
        (0.0, 0.5, None),
        (6.0688, 2.3, 1.59252),
        (-11.6511, 0.6, None),
        (6.7947, 1.6, 1.696797),  # 15
        (-10.0461, 0.5, 1.85026),
        (3.9754, d17, None),
        (9.8672, 2.3, 1.48749),
        (-36.496, d19, None),
        (0.0, 0.21, 1.51633),  # 20
        (0.0, 0.39, None),
        (0.0, 0.5, 1.51633),
        (0.0, d23, None),  # 23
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=38.24)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
