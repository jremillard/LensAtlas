"""Zoom lens, 12 elements, 6.048 to 29.95806 mm, f/3.6236 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d8, d13, d14, d19, d21
    1: (1.66906, 0.69996, 8.68986, 6.41501, 4.02302, 4.97272),
    2: (3.33053, 5.50353, 3.88513, 5.12517, 4.25448, 6.00781),
    3: (5.07764, 7.99299, 1.39688, 1.19915, 12.71186, 1.49982),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3222, 8.2067e-06, 7.9299e-08, -6.6598e-10),
    11: (-0.1881, 0.00010254, -8.9315e-05, 4.8255e-06),
    12: (-0.3428, -0.00017797, 3.3674e-06, 0.0),
    13: (-0.1944, 3.5521e-05, -8.4873e-05, 5.2852e-06),
    15: (-0.5903, 6.5968e-05, -7.8382e-06, 1.8797e-06),
    16: (-0.7555, 0.0006728, -1.7143e-05, 2.7781e-06),
    20: (-0.7057, -4.2663e-06, 5.2093e-06, -1.6788e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (55.7076, 1.0, 2.14352),  # 1
        (13.068, 1.7, None),
        (0.0, 9.8, 2.14352),
        (0.0, 0.2, None),
        (35.2628, 2.2, 1.7432),  # 5
        (-25.7069, 0.15, None),
        (18.3036, 1.8, 1.8061),
        (-148.8809, d8, None),
        (-28.2459, 0.5, 1.816),
        (11.7462, 0.9, None),  # 10
        (-15.5515, 0.5, 1.73),
        (-6.7295, 0.6, 1.6935),
        (108.387, d13, None),
        (0.0, d14, None),
        (6.2601, 2.5, 1.83481),  # 15
        (-19.9479, 0.15, None),
        (11.7692, 1.6, 1.6968),
        (-22.5257, 0.5, 2.00069),
        (4.5015, d19, None),
        (9.2714, 1.6, 1.5254),  # 20
        (29.6154, d21, None),
        (72.3506, 0.6, 2.14352),
        (11.1612, 2.0, 1.51633),
        (-17.0899, 0.6, None),
        (0.0, 0.8, 1.51633),  # 25
        (0.0, 0.4994, None),  # 26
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
lens = build(table, epd=epd, angle=36.8)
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
