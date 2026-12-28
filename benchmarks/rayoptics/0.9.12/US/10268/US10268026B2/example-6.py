"""US10268026B2/example-6: zoom lens, 9 elements, 1 to 1.011 mm, f/2.06 to 2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d16, d18
    1: (1.0, 2.057, 38.624, 1e10, 0.559, 0.293, 0.639),
    2: (0.983, 2.056, None, 27.279, 0.559, 0.201, 0.731),
    3: (1.011, 2.219, None, 5.424, 0.413, 0.162, 0.916),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2677, -3.7914e-02, -3.4715e-01, 7.9334e-01, -2.7509e+00),
    16: (0.0, 3.9172e-01, 7.631e-01, -6.1183e-02, 4.3105e+00),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (3.0675, 0.0865, (1.5889, 61.18)),  # 1
        (0.6059, 0.4621, None),
        (-1.7942, 0.0703, (1.6477, 33.72)),
        (-2.6821, 0.0054, None),
        (2.8738, 0.127, (1.9108, 35.25)),  # 5
        (-9.233, 0.2432, None),
        (0.0, d7, None),
        (0.0, 0.0054, None),  # 8: stop
        (0.9156, 0.2795, (1.4978, 82.57)),
        (-2.5496, 0.03, None),  # 10
        (1.3142, 0.1424, (1.816, 46.59)),
        (-3.3908, 0.054, (1.6398, 34.55)),
        (0.9273, 0.1943, None),
        (-1.1082, 0.1395, (1.7408, 27.74)),
        (3.2628, 0.117, (1.8513, 40.1)),  # 15
        (-1.8675, d16, None),
        (4.0834, 0.1277, (1.618, 63.34)),
        (-6.8503, d18, None),
        (0.0, 0.0859, (1.5168, 64.2)),
        (0.0, 0.0541, None),  # 20
        (0.0, 0.0378, (1.5168, 64.2)),
        (0.0, 0.038, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
