"""US10782512B2/example-1: zoom lens, 18 elements, 16.49 to 77.79 mm, f/2.72. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d27, d32
    1: (16.49, 2.72, 43.2, 2.1, 18.846, 1.434, 9.397, 37.993874),
    2: (35.0, 2.72, None, 17.73, 7.642, 6.306, 4.525, 49.377794),
    3: (77.79, 2.72, None, 35.502, 1.11, 9.411, 1.42, 63.528107),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.91866e-05, -3.07743e-08, -1.44905e-10, 1.15106e-12, -1.9869e-15),
    23: (0.0, 3.75789e-06, -1.80254e-08, 0.0, 0.0, 0.0),
    32: (0.0, 7.4636e-06, 8.05331e-09, -4.65179e-11, 2.16314e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d27, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (142.08408, 1.8, (1.84666, 23.8)),  # 1
        (61.989, 6.8, (1.59319, 67.9)),
        (2234.55748, 0.1, None),
        (54.61907, 4.4, (1.816, 46.6)),
        (160.87634, d5, None),  # 5
        (111.35036, 0.2, (1.56093, 36.6)),
        (74.66256, 1.2, (1.816, 46.6)),
        (13.29818, 6.45, None),
        (-26.94042, 1.0, (1.816, 46.6)),
        (41.14663, 0.8, None),  # 10
        (38.15106, 4.5, (1.84666, 23.8)),
        (-28.49989, 0.5, None),
        (-21.99346, 1.0, (1.883, 40.7)),
        (-53.69291, d14, None),
        (0.0, 1.6, None),  # 15: stop
        (237.4024, 3.5, (1.54814, 45.8)),
        (-29.52544, 0.15, None),
        (41.68613, 4.2, (1.51742, 52.2)),
        (-26.949, 1.1, (1.902, 25.3)),
        (-425.16586, 0.1, None),  # 20
        (37.61777, 2.85, (1.49782, 82.6)),
        (-64.06628, d22, None),
        (-69.82119, 0.8, (1.7905, 45)),
        (24.8201, 2.0, (1.902, 25.3)),
        (100.53108, 2.55, None),  # 25
        (-22.07831, 1.0, (1.816, 46.6)),
        (-33.57787, d27, None),
        (0.0, 4.6, (1.49782, 82.6)),
        (-20.9967, 0.1, None),
        (71.45078, 6.1, (1.49782, 82.6)),  # 30
        (-20.0484, 1.2, (1.88202, 37.2)),
        (-55.06437, d32, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
