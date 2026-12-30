"""Zoom lens, 18 elements, 12.391 to 48.5427 mm, f/4.097 to 4.0994. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d2, d11, d27, d29, d33
    1: (1.2391, 1e10, 1.0, 36.0687, 1.5475, 9.0915, 12.5002),
    2: (2.99966, 1e10, 18.7257, 6.9759, 5.4714, 7.3312, 27.3088),
    3: (4.85421, 1e10, 38.5878, 1.3, 4.6132, 13.5389, 36.0084),
    4: (1.22424, 201.9483, 1.0, 36.0687, 2.3344, 8.3046, 12.5002),
    5: (2.8667, 196.3433, 18.7257, 6.9759, 8.5287, 4.2738, 27.3088),
    6: (4.47449, 168.108, 38.5878, 1.3, 10.5943, 7.5577, 36.0084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.34853e-05, 2.50321e-08, 1.08908e-09, -9.76278e-12, 0.0),
    6: (0.0, -1.99148e-05, -1.11313e-07, 2.58898e-09, -2.62678e-11, 0.0),
    10: (0.0, 1.98525e-05, 7.19009e-08, 1.16057e-10, 1.75533e-12, 0.0),
    24: (0.0, 1.11784e-05, -2.95173e-07, 2.52631e-09, -2.46151e-11, 8.75845e-14),
    25: (0.0, 8.16179e-05, -1.88253e-07, 2.81057e-09, -1.84232e-11, 0.0),
    26: (0.0, -1.82918e-05, -1.21185e-07, 1.24164e-09, -7.41193e-12, 0.0),
}  # fmt: skip


def rows(d2, d11, d27, d29, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (56.4125, 6.0693, 1.59282),  # 1
        (166.5846, d2, None),
        (84.369, 1.3, 1.883),
        (12.7689, 5.6656, None),
        (30.0107, 1.3, 1.6935),  # 5
        (15.0273, 3.8732, None),
        (86.8704, 0.8, 1.883),
        (21.836, 10.5159, 1.6727),
        (-21.8236, 0.2, None),
        (-20.1793, 1.0, 1.77377),  # 10
        (-36.4654, d11, None),
        (0.0, 1.0, None),
        (35.2263, 2.2633, 1.92286),
        (62.3832, 0.2, None),
        (16.7084, 4.3134, 1.618),  # 15
        (98.651, 0.9912, None),
        (39.077, 0.8, 1.90366),
        (11.8702, 5.2808, 1.618),
        (-77.0307, 0.8, 1.883),
        (137.0835, 1.0663, None),  # 20
        (273.0431, 0.8, 1.8042),
        (32.0535, 2.0185, 1.883),
        (68.0309, 2.9136, None),
        (-21.2856, 0.8, 1.88202),
        (-121.9508, 0.2, None),  # 25
        (26.5838, 4.3812, 1.4971),
        (-16.9039, d27, None),
        (77.0646, 0.8, 1.92119),
        (31.45, d29, None),
        (44.952, 4.0904, 1.75211),  # 30
        (-49.3023, 0.4011, None),
        (-51.1314, 1.0, 1.883),
        (175.4727, d33, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 35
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=51.9472)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=25.8372)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=16.559)
out["ih_3"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_4"] = focus(lens)
epd, distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_5"] = focus(lens)
epd, distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
