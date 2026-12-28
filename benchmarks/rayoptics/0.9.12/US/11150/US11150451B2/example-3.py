"""US11150451B2/example-3: zoom lens, 14 elements, 51.49 to 242.46 mm, f/4.49 to 6.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d25
    1: (51.49, 4.49, 16.0, 2.623, 29.11, 21.608, 19.71979),
    2: (146.98, 5.35, 5.5, 30.816, 11.057, 10.801, 43.124744),
    3: (242.46, 6.35, 3.4, 37.312, 1.75, 2.284, 70.636989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.74297e-06, -3.79343e-09, 1.13866e-11, -1.06621e-13),
}  # fmt: skip


def rows(d5, d12, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.50796, 3.877, (1.5168, 63.9)),  # 1
        (160.826, 0.15, None),
        (60.9327, 2.0, (1.8919, 37.1)),
        (35.47039, 7.429, (1.49782, 82.6)),
        (-263.78226, d5, None),  # 5
        (143.24691, 1.5, (1.49782, 82.6)),
        (45.94533, 2.613, None),
        (-93.19985, 1.5, (1.755, 52.3)),
        (98.93609, 2.6, None),
        (-59.00326, 1.5, (1.755, 52.3)),  # 10
        (49.53829, 3.099, (1.80809, 22.7)),
        (-395.65819, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (26.4, 4.435, (1.61557, 64.2)),
        (-108.15758, 1.5, (1.65055, 33)),  # 15
        (1060.5067, 14.393, None),
        (131.84354, 1.5, (2.001, 29.1)),
        (23.34947, 3.867, (1.49782, 82.6)),
        (-62.51733, 0.405, None),
        (73.9824, 2.633, (1.7632, 29.5)),  # 20
        (-140.65166, d21, None),
        (-69.02433, 2.77, (1.85895, 22.7)),
        (-32.89941, 4.169, None),
        (-26.76944, 1.5, (1.7725, 49.6)),
        (105.64282, d25, None),  # 25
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
