"""US11131829B2/example-2: zoom lens, 12 elements, 15.51 to 43.48 mm, f/3.64 to 6.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d23
    1: (15.51, 3.64, 41.38, 20.69, 1.29, 1.0, 11.49),
    2: (28.0, 4.94, 26.01, 7.29, 2.68, 3.38, 17.56),
    3: (43.48, 6.5, 17.44, 0.95, 2.27, 5.96, 25.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.4525e-05, -8.5425e-08, -6.17411e-10, -9.86572e-13),
    7: (0.0, -5.29787e-05, 4.51842e-08, -7.65427e-09, 8.8241e-11),
    8: (0.0, 2.61593e-05, 2.85787e-07, -8.4747e-09, 1.13957e-10),
}  # fmt: skip


def rows(d6, d14, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.696, 1.25, (1.7725, 49.6)),  # 1
        (10.363, 6.93, None),
        (-68.591, 0.8, (1.7725, 49.5)),
        (25.84, 0.8, None),
        (28.152, 2.51, (1.84666, 23.8)),  # 5
        (178.156, d6, None),
        (11.677, 3.28, (1.55332, 71.7)),
        (-54.331, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (10.499, 2.73, (1.497, 81.5)),  # 10
        (-1879.96, 0.6, (1.8515, 40.8)),
        (8.434, 1.95, None),
        (39.927, 1.84, (1.6134, 44.3)),
        (-77.117, d14, None),
        (12.176, 2.54, (1.497, 81.5)),  # 15
        (-41.029, d16, None),
        (84.79, 0.6, (1.734, 51.5)),
        (10.31, 1.63, None),
        (25.892, 3.59, (1.51823, 58.9)),
        (-10.209, 0.7, (1.8515, 40.8)),  # 20
        (187.725, 4.26, None),
        (100.265, 2.59, (2.00069, 25.5)),
        (-81.197, d23, None),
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
