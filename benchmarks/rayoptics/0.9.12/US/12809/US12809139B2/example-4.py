"""Zoom lens, 19 elements, 16.48 to 242.5 mm, f/3.61 to 6.9. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d12, d21, d30, d33
    1: (4.5651, 1.5716, 33.5376, 13.4937, 12.0037, 22.593799),
    2: (11.5108, 40.7114, 12.5729, 6.6573, 46.8095, 22.552097),
    3: (35.1449, 74.5819, 1.8, 1.8, 72.7524, 22.553141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.36411e-05, -4.60758e-07, 3.04297e-09, -8.64361e-12, 0.0),
    9: (0.0, 4.77811e-06, -4.51453e-07, 2.98017e-09, -8.20791e-12, 0.0),
    21: (0.0, -6.54233e-06, -7.46116e-09, 3.43006e-10, -1.84406e-12, 0.0),
    22: (0.0, -1.81016e-05, -5.68522e-08, 3.37094e-10, 0.0, 0.0),
    23: (0.0, 1.29457e-05, -9.3784e-08, 4.66364e-10, 0.0, 0.0),
    29: (0.0, -9.01196e-07, -8.94787e-10, 9.63729e-12, 6.55361e-13, 0.0),
    30: (0.0, -9.63943e-06, -2.05196e-08, 5.09093e-10, -1.10749e-11, 5.50621e-14),
}  # fmt: skip


def rows(d5, d12, d21, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (116.3748, 1.55, 1.77047),  # 1
        (68.3039, 6.9297, 1.55032),
        (-2997.5168, 0.15, None),
        (87.1562, 4.4452, 1.59282),
        (302.8455, d5, None),  # 5
        (529.8137, 0.9, 2.001),
        (17.4115, 5.9157, None),
        (-52.6206, 1.0, 1.59201),
        (43.9475, 0.3972, None),
        (47.5334, 6.2138, 1.84666),  # 10
        (-24.0353, 0.7, 1.8707),
        (-207.0889, d12, None),
        (0.0, 1.0, None),
        (39.0214, 2.9898, 1.56732),
        (-56.7981, 0.15, None),  # 15
        (31.9627, 3.147, 1.437),
        (-49.0264, 0.9, 2.001),
        (-1059.6443, 2.9815, None),
        (-32.2654, 1.7584, 1.80518),
        (-21.1686, 0.9, 1.59201),  # 20
        (72.6089, d21, None),
        (25.7264, 4.029, 1.55332),
        (-45.7796, 0.15, None),
        (63.7008, 2.4029, 1.437),
        (-281.8985, 0.15, None),  # 25
        (80.8058, 0.9, 2.001),
        (21.058, 4.9262, 1.5941),
        (-140.2849, 1.8556, None),
        (39.7565, 0.9, 1.59201),
        (17.3521, d30, None),  # 30
        (147.0748, 4.7991, 1.64769),
        (-78.3862, 0.7, 2.00069),
        (-251.1533, d33, None),  # 33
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
lens = build(table, epd=epd, angle=43.26)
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
