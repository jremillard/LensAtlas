"""US11221463B2/example-9: zoom lens, 12 elements, 8.16 to 24.5 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d18
    1: (8.16, 4.08, 57.21, 25.74, 28.73, 2.0),
    2: (14.14, 4.08, None, 8.67, 15.86, 15.37),
    3: (24.5, 4.08, None, 2.0, 4.79, 35.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.09903e-05, -3.99054e-08, -7.62653e-16, -1.63243e-13),
    4: (-0.822, 1.11404e-05, 7.80828e-08, -1.13114e-09, 1.2337e-12),
    8: (0.0, -6.44544e-06, 9.3272e-08, 0.0, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    11: (0.0, -4.96485e-06, 6.59692e-08, -5.9962e-10, 0.0),
    12: (0.0, 3.2339e-05, -9.37876e-08, -1.87194e-09, 0.0),
    19: (0.0, -4.98509e-06, 0.0, 0.0, 0.0),
    20: (0.0, 1.4836e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.089, 2.4, (1.7725, 49.6)),  # 1
        (17.65, 5.0, None),
        (33.81, 2.5, (1.7432, 49.34)),
        (13.943, 10.84, None),
        (-30.694, 1.8, (1.437, 95.1)),  # 5
        (37.681, 4.7, (1.883, 40.76)),
        (-141.997, d7, None),
        (46.997, 2.59, (1.55332, 71.68)),
        (978.999, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (15.422, 8.18, (1.497, 81.54)),
        (-36.365, 1.53, None),
        (145.373, 3.81, (1.54072, 47.23)),
        (-11.16, 0.9, (1.816, 46.62)),
        (13.886, 6.36, (1.497, 81.61)),  # 15
        (-16.582, 0.3, None),
        (37.219, 0.8, (1.816, 46.62)),
        (23.131, d18, None),
        (124.447, 4.8, (1.4971, 81.56)),
        (-22.24, 1.0, None),  # 20
        (-24.187, 1.5, (1.90366, 31.32)),
        (-38.662, 15.24, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
