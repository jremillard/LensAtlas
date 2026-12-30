"""Zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d20, d22, d26
    1: (7.77397, 64.761, 2.5, 12.355, 4.172, 13.703387),
    2: (17.1233, 16.002, 10.994, 28.806, 3.955, 19.415959),
    3: (23.2534, 3.958, 21.579, 14.836, 2.0, 30.990456),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.03915e-06, 2.46295e-09, -2.53532e-12, 3.74583e-15, -6.349e-19),
    3: (0.0, -2.78528e-07, -3.14446e-10, 3.58529e-13, -1.27209e-16, 0.0),
    23: (0.0, 6.52833e-06, 1.33655e-08, -7.01957e-12, 5.45626e-14, 0.0),
    26: (0.0, -2.26773e-06, -1.49552e-09, 2.69475e-11, -3.21917e-14, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (200.0, 2.9, 1.74389),  # 1
        (27.7802, 14.448, None),
        (1296.6773, 2.1, 1.69343),
        (34.8575, 9.043, 1.85),
        (174.0595, d5, None),  # 5
        (96.786, 6.874, 1.804),
        (-52.4305, 1.5, 1.84666),
        (-177.3376, 1.0, None),
        (43.5282, 1.5, 1.84666),
        (26.9388, 11.032, 1.59319),  # 10
        (-99.1173, d11, None),
        (0.0, 2.808, None),
        (-44.365, 1.3, 1.804),
        (71.1308, 1.016, None),
        (416.3908, 1.3, 1.71999),  # 15
        (23.6979, 5.43, 1.80809),
        (-136.8595, 7.916, None),
        (2542.1309, 1.5, 1.902),
        (30.4377, 6.844, 1.59319),
        (-35.3418, d20, None),  # 20
        (43.9437, 6.5, 1.48749),
        (-380.1806, d22, None),
        (-107.1075, 8.5, 1.55332),
        (-86.8745, 7.112, None),
        (-22.863, 1.5, 1.67798),  # 25
        (-40.7153, d26, None),  # 26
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
lens = build(table, epd=epd, angle=45.4)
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
