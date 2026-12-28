"""US11194138B2/example-4: zoom lens, 20 elements, 10.77 to 20.39 mm, f/2.53 to 2.83. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d14, d23, d29
    1: (10.77, 2.53, 87.64, 67.36, 12.1, 3.0),
    2: (20.39, 2.83, 42.56, 4.76, 12.32, 27.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.56914e-07, 1.91191e-10, -1.36602e-14, 3.98716e-17, -1.39781e-19),
    23: (0.0, 3.50876e-06, -6.28868e-10, -2.40355e-12, 3.48706e-15, -9.82999e-19),
}  # fmt: skip


def rows(d14, d23, d29):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.007, 3.5, (1.91082, 35.3)),  # 1
        (32.263, 26.06, None),
        (-373.012, 2.1, (1.8515, 40.8)),
        (94.277, 8.61, None),
        (-107.334, 2.0, (1.59522, 67.7)),  # 5
        (64.854, 14.45, (1.883, 40.8)),
        (-78.886, 5.71, None),
        (-45.365, 2.2, (1.59522, 67.7)),
        (116.053, 3.48, None),
        (1432.742, 11.45, (1.7725, 49.6)),  # 10
        (-51.451, 3.88, None),
        (-53.08, 1.8, (1.59522, 67.7)),
        (97.078, 5.25, (1.804, 46.6)),
        (-2237.484, d14, None),
        (0.0, 2.0, None),  # 15: stop
        (145.083, 6.25, (1.90366, 31.3)),
        (-38.62, 1.4, (1.8081, 22.8)),
        (363.948, 11.12, None),
        (-69.112, 1.75, (1.804, 46.6)),
        (30.912, 6.35, (1.72825, 28.5)),  # 20
        (-163.245, 1.6, None),
        (35.621, 7.7, (1.497, 81.5)),
        (-100.029, d23, None),
        (-66.247, 1.4, (1.83481, 42.7)),
        (89.24, 10.45, (1.43875, 94.7)),  # 25
        (-36.902, 0.8, None),
        (60.716, 13.6, (1.43875, 94.7)),
        (-27.559, 1.8, (1.883, 40.8)),
        (-51.454, d29, None),
        (-106.874, 1.9, (1.7725, 49.6)),  # 30
        (106.874, 7.6, (1.43875, 94.7)),
        (-60.437, 1.0, None),
        (80.316, 4.15, (1.59349, 67)),
        (552.233, 42.04, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
