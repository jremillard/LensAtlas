"""Zoom lens, 20 elements, 24.72 to 194 mm, f/4.12 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d20, d28, d31, d35
    1: (6.0, 1.5, 17.47125, 8.24386, 6.00186, 10.03309, 9.289134),
    2: (9.99998, 18.5335, 8.41504, 2.43196, 7.14502, 14.70182, 17.455829),
    3: (17.9153, 35.68354, 3.49296, 1.4, 5.60349, 17.27531, 40.094599),
    4: (29.846, 55.45436, 0.78316, 1.44036, 2.49999, 20.33845, 45.372062),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (5.0, 9.24936e-06, 4.48621e-09, -4.48203e-11, 1.65001e-13),
    14: (4.8635, -1.80704e-06, 1.46957e-08, -7.35664e-11, -5.50824e-13),
    16: (-0.9271, -4.5272e-06, 2.52623e-08, -1.1142e-10, 1.41519e-13),
    28: (0.0568, 1.62692e-05, -9.59061e-09, -6.35322e-11, 1.73247e-13),
    31: (0.0365, -5.49985e-06, 5.29125e-08, -9.39998e-11, 1.17057e-13),
}  # fmt: skip


def rows(d5, d14, d20, d28, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (157.9423, 2.0, 1.84666),  # 1
        (81.8879, 5.9036, 1.59319),
        (-2013.3747, 0.1, None),
        (63.5017, 4.6636, 1.618),
        (210.8809, d5, None),  # 5
        (318.1018, 1.25, 1.883),
        (16.7008, 4.7201, None),
        (704.9777, 1.35, 1.940573),
        (35.9277, 0.1354, None),
        (25.6246, 4.3288, 1.92286),  # 10
        (-84.8316, 1.1878, None),
        (-26.8353, 2.5514, 1.759928),
        (-14.0619, 1.1, 1.883),
        (-120.1155, d14, None),
        (0.0, 1.7168, None),  # 15
        (25.0707, 2.5492, 1.650119),
        (50.5707, 1.8201, None),
        (2141.2793, 3.9646, 1.718816),
        (-19.4561, 1.2, 1.95),
        (-40.3974, d20, None),  # 20
        (33.1155, 2.743, 1.622989),
        (102.1338, 0.1, None),
        (26.3197, 4.3495, 1.95),
        (14.1783, 4.4212, 1.48749),
        (72.5822, 1.6811, None),  # 25
        (-306.2709, 4.3812, 1.49782),
        (-18.7373, 1.25, 1.882023),
        (-24.4766, d28, None),
        (119.2349, 3.5589, 1.805628),
        (-33.6869, 1.0, 1.85108),  # 30
        (32.8619, d31, None),
        (-22.4629, 1.25, 1.883),
        (-43.8572, 0.1, None),
        (61.507, 4.1976, 1.68926),
        (0.0, d35, None),  # 35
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
lens = build(table, epd=epd, angle=41.9483)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
