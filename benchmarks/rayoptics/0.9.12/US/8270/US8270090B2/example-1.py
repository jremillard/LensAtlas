"""US8270090B2/example-1: zoom lens, 12 elements, 5.07 to 17.8 mm, f/3.56 to 5.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.07, 3.56, 40.455, 0.5, 11.94, 5.37, 1.51),
    2: (9.4, 4.52, None, 7.19, 5.25, 3.89, 2.99),
    3: (17.8, 5.02, None, 11.94, 0.5, 2.05, 4.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.55943e-05, -8.82117e-07, 7.92269e-09, -8.91766e-11),
    6: (0.0, -1.11159e-04, 3.27232e-09, 0.0, 0.0),
    7: (0.0, -3.42615e-05, -7.16361e-07, 9.1725e-09, -6.93053e-11),
    13: (0.0, -2.18121e-04, -5.57157e-05, 8.11255e-06, -3.75677e-07),
    14: (0.0, 4.45866e-07, -5.4727e-05, 9.16207e-06, -4.54345e-07),
    16: (0.0, -4.68757e-04, -3.89983e-05, 6.28092e-06, -3.862e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.019, 0.8, (2.00069, 25.46)),  # 1
        (9.776, 2.0, None),
        (0.0, 8.2, (2.00069, 25.46)),
        (0.0, 0.3, None),
        (15.93, 2.83, (1.76802, 49.24)),  # 5
        (-20.949, 0.5, (1.92286, 20.88)),
        (-21.297, d7, None),
        (49.723, 0.5, (1.883, 40.76)),
        (7.369, 1.21, None),
        (-18.724, 0.45, (1.883, 40.76)),  # 10
        (8.949, 1.03, (1.92286, 20.88)),
        (5779.908, d12, None),
        (7.575, 1.55, (1.61881, 63.85)),
        (-748.191, 1.0, None),
        (0.0, d15, None),  # 15: stop
        (7.389, 2.21, (1.62299, 58.12)),
        (-8.667, 0.54, (1.92286, 20.88)),
        (-15.24, d18, None),
        (-15.019, 0.5, (2.0033, 28.27)),
        (4.385, 2.76, (1.497, 81.54)),  # 20
        (23.375, 0.95, None),
        (16.401, 1.86, (1.84666, 23.78)),
        (-170.129, 2.97, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.37, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
