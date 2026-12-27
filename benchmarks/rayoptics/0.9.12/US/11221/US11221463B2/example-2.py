"""US11221463B2/example-2: zoom lens, 13 elements, 8.16 to 24.64 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.16, 4.08, 57.54, 25.19, 23.6, 1.0),
    2: (14.18, 4.08, None, 7.89, 13.6, 14.97),
    3: (24.64, 4.08, None, 0.3, 5.62, 37.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.25658e-05, -2.18345e-07, 4.95599e-10, -7.55349e-13),
    4: (-0.807, -1.11768e-06, -2.32798e-07, 1.96365e-14, 1.86656e-12),
    8: (0.0, -7.63903e-06, 8.93104e-08, 2.07003e-12, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, -5.38169e-14, 0.0),
    11: (0.0, -3.53872e-06, 2.85781e-08, -9.97145e-11, 0.0),
    12: (0.0, 2.30938e-05, -8.86219e-09, -1.56344e-10, 0.0),
    20: (0.0, 2.45361e-05, 9.02847e-09, 7.6162e-12, 0.0),
    21: (0.0, 5.41154e-05, -4.72043e-08, -1.01267e-11, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (96.531, 2.4, (1.7725, 49.6)),  # 1
        (16.78, 1.91, None),
        (16.914, 2.5, (1.7432, 49.34)),
        (10.682, 13.53, None),
        (-27.892, 1.8, (1.437, 95.1)),  # 5
        (44.851, 5.42, (1.90043, 37.37)),
        (-173.134, d7, None),
        (39.925, 2.93, (1.55332, 71.68)),
        (186.546, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (18.195, 6.59, (1.497, 81.54)),
        (-59.178, 2.63, None),
        (18.193, 2.17, (1.437, 95.1)),
        (163.829, 1.0, (1.816, 46.62)),
        (17.343, 1.34, None),  # 15
        (56.94, 5.25, (1.497, 81.61)),
        (-11.704, 0.9, (1.816, 46.62)),
        (25.447, 2.92, (1.54072, 47.23)),
        (-15.475, d19, None),
        (56.451, 4.8, (1.4971, 81.56)),  # 20
        (-34.288, 1.0, None),
        (-39.292, 1.5, (2.001, 29.13)),
        (-73.259, 15.57, None),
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
