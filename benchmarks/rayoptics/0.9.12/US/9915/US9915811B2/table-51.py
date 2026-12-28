"""US9915811B2/table-51: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 27.248, 5.11, 25.42, 66.011809),
    2: (34.99, 4.6, 39.0, 17.502, 9.233, 16.55, 74.875919),
    3: (43.87, 4.6, 32.5, 9.675, 15.476, 5.87, 85.564091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.736e-06, -1.235e-09, 2.36e-13, -2.427e-15),
    29: (0.0, -3.584e-06, 2.059e-09, -1.162e-11, 4.874e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.3, 2.05, (1.816, 46.6)),  # 1
        (27.5, 0.2, (1.52972, 42.7)),
        (23.026, 7.58, None),
        (50.032, 1.65, (1.72916, 54.7)),
        (27.123, 9.23, None),  # 5
        (-119.3, 2.0, (1.72916, 54.7)),
        (58.906, 5.65, None),
        (62.025, 7.43, (1.72047, 34.7)),
        (-247.562, d9, None),
        (74.635, 3.8, (1.6134, 44.3)),  # 10
        (803.387, 2.07, None),
        (129.693, 1.5, (1.8, 29.9)),
        (28.74, 6.08, (1.60342, 38)),
        (-678.444, 6.519, None),
        (59.735, 3.83, (1.48749, 70.2)),  # 15
        (-95.576, 1.58, None),
        (0.0, d17, None),  # 17: stop
        (-79.495, 1.5, (1.83481, 42.7)),
        (33.95, 4.95, (1.65412, 39.7)),
        (-56.518, 0.98, None),  # 20
        (-254.8, 1.5, (1.834, 37.2)),
        (56.444, 1.03, None),
        (53.174, 2.52, (1.80518, 25.4)),
        (209.861, d24, None),
        (33.84, 6.0, (1.618, 63.4)),  # 25
        (0.0, 1.5, (1.72916, 54.7)),
        (21.95, 12.16, (1.497, 81.6)),
        (-54.079, 0.75, None),
        (198.653, 0.27, (1.52972, 42.7)),
        (198.653, 2.1, (1.834, 37.2)),  # 30
        (34.541, 6.33, (1.48749, 70.2)),
        (-1261.416, d32, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
