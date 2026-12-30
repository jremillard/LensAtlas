"""Zoom lens, 18 elements, 7.873 to 245.67 mm, f/1.98 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, object distance, d6, d8, d15, d24, d29
    1: (3.97626, 1e10, 0.636, 0.12, 73.135, 20.988, 2.622),
    2: (57.8895, 1e10, 23.059, 48.75, 2.082, 22.173, 1.437),
    3: (61.2643, 1718.36, 23.059, 48.75, 2.082, 8.072, 15.538),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    28: (0.0, -9.1578389e-06, 5.2031773e-08, -3.6915998e-08, -2.0432049e-10, -1.6288464e-11, -5.9403195e-12, -3.5452141e-13, -1.2425538e-14, -2.4906394e-16, 5.768158e-17, -9.0477439e-18, 5.2994068e-20, -5.9809851e-20, 4.4361598e-21, 2.8331841e-22, -5.6964229e-23, -8.6141422e-25),
    29: (0.0, 2.9975843e-06, 4.4163442e-08, -3.1254505e-08, -7.7805523e-10, 3.3242018e-11, -6.331188e-12, -8.709598e-14, -2.2417719e-14, -3.1277014e-16, 4.3814018e-18, 2.1495819e-18, 2.6849638e-19, -3.5645249e-20, -2.3722486e-21, -2.0442342e-22, 1.011728e-23, -3.1850201e-25),
}  # fmt: skip


def rows(d6, d8, d15, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (107.38898, 2.28, 1.98893),  # 1
        (70.82321, 1.0, None),
        (69.89563, 11.198, 1.43875),
        (2775.08338, 0.12, None),
        (94.64522, 5.192, 1.7973),  # 5
        (242.72204, d6, None),
        (52.55441, 5.711, 1.43922),
        (220.16932, d8, None),
        (103.34958, 1.0, 2.07168),
        (13.18186, 7.479, None),  # 10
        (-61.89294, 6.689, 2.02186),
        (-15.45257, 1.95, 1.90254),
        (46.02502, 0.273, None),
        (22.42694, 3.994, 1.44528),
        (167.17412, d15, None),  # 15
        (0.0, 3.255, None),
        (54.0084, 3.903, 1.8552),
        (-55.3338, 1.72, 1.79743),
        (47.16279, 1.716, None),
        (56.26379, 8.447, 1.50311),  # 20
        (-69.32384, 0.137, None),
        (59.21197, 4.148, 1.49793),
        (-42.72642, 0.987, 1.7983),
        (90.6575, d24, None),
        (84.63103, 9.707, 1.50311),  # 25
        (-23.44051, 1.062, 1.79599),
        (-99.37083, 0.189, None),
        (66.19415, 7.671, 1.58313),
        (-29.01928, d29, None),
        (-35.1534, 1.125, 1.78779),  # 30
        (29.63918, 7.834, 1.52264),
        (-23.51247, 2.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 8.495, None),  # 35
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=36.0)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=1.1)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=1.1)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
