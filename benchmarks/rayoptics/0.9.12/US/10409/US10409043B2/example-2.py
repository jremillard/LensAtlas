"""Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.9. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d13, d26, d28
    1: (5.16667, 1.2, 22.0, 5.2, 9.8),
    2: (7.64, 13.9, 6.1, 8.78, 14.8),
    3: (10.0345, 23.2, 1.5, 14.4, 15.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.8118e-05, -1.64047e-07, 4.26213e-10, -5.47014e-13),
    13: (0.0, -8.45829e-06, 2.53106e-08, -1.622e-09, 1.06953e-11),
    15: (0.0, -8.35604e-06, 3.00666e-08, -1.56105e-09, 0.0),
    16: (0.0, 4.98849e-05, 4.71546e-08, 0.0, 0.0),
    23: (0.0, -1.4689e-05, -3.34594e-07, 0.0, 0.0),
    24: (0.0, 3.7721e-07, -3.15609e-07, -1.42238e-09, 1.85664e-11),
    27: (0.0, -9.43792e-07, -4.37993e-08, 2.66683e-10, 0.0),
}  # fmt: skip


def rows(d3, d13, d26, d28):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (49.101, 1.6, 1.94595),  # 1
        (35.955, 6.34, 1.804),
        (238.109, d3, None),
        (32230.587, 0.2, 1.56093),
        (92.951, 1.51, 1.883),  # 5
        (11.709, 6.33, None),
        (-61.701, 1.0, 1.72916),
        (40.995, 0.94, None),
        (38.612, 4.05, 1.84666),
        (-35.701, 1.0, None),  # 10
        (-18.79, 2.4, 1.68893),
        (-13.145, 1.0, 1.85135),
        (-31.982, d13, None),
        (0.0, 0.8, None),
        (22.706, 3.2, 1.55332),  # 15
        (-58.429, 0.3, None),
        (46.573, 5.34, 1.84666),
        (-12.743, 0.9, 1.72825),
        (35.112, 1.91, None),
        (-28.666, 1.21, 1.80809),  # 20
        (24.685, 4.43, 1.49782),
        (-15.272, 0.5, None),
        (24.333, 2.63, 1.4971),
        (-70.0, 1.5, None),
        (43.446, 0.8, 1.5168),  # 25
        (15.925, d26, None),
        (24.203, 2.37, 1.4971),
        (220.78, d28, None),
        (0.0, 0.5, 1.5168),
        (0.0, 1.11, None),  # 30
        (0.0, 1.59, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.7, 1.5168),
        (0.0, 0.7, None),  # 34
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
lens = build(table, epd=epd, angle=42.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
