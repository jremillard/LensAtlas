"""US8212913B2/table-55: zoom lens, 12 elements, 4.753 to 83.985 mm, f/2.92 to 5.12. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7526, 2.91908, 38.5676, 0.6, 29.5571, 6.7252, 5.1844, 0.876192),
    2: (33.0026, 3.31384, None, 23.7546, 3.7147, 3.1728, 11.6686, 0.871782),
    3: (83.9848, 5.1233, None, 28.3353, 2.1, 23.7256, 3.0057, 0.86888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 9.47607e-05, -1.26149e-06, 0.0, 0.0),
    9: (0.0, 1.01574e-04, -9.95207e-07, 0.0, 0.0),
    16: (0.0, -2.66627e-04, -2.67386e-06, -2.15463e-07, 2.67509e-09),
    19: (0.0, -3.79416e-05, 1.71788e-06, -2.34932e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.37395, 1.15, (1.84666, 23.8)),  # 1
        (30.08727, 5.2646, (1.497, 81.6)),
        (1248.31339, 0.15, None),
        (26.60463, 3.536, (1.76586, 46.2)),
        (58.56231, d5, None),  # 5
        (29.85248, 0.7, (2.0006, 25.5)),
        (8.29795, 4.2721, None),
        (-25.68526, 0.8, (1.75605, 47.8)),
        (14.5927, 1.5988, None),
        (16.76461, 1.9427, (1.94595, 18)),  # 10
        (-103.02313, 0.45, (1.808, 40.8)),
        (77.76048, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.81557, 1.6847, (1.696, 48.5)),
        (-551.81799, 1.855, None),  # 15
        (10.46051, 2.1796, (1.67502, 56.6)),
        (-8.55, 0.45, (1.74705, 30.9)),
        (6.49452, d18, None),
        (13.09103, 2.5, (1.51357, 67.7)),
        (-12.56166, 0.45, (1.82925, 29.2)),  # 20
        (-22.44559, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
