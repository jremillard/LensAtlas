"""US9523843B2/table-3: zoom lens, 20 elements, 18.556 to 291.576 mm, f/3.63 to 5.88. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d28, d35
    1: (18.55566, 3.63338, 38.94112, 2.127, 34.0778, 3.362, 9.4601, 39.171624),
    2: (103.95947, 5.6273, None, 55.3228, 11.3547, 10.6767, 2.1455, 70.496506),
    3: (291.57591, 5.88308, None, 79.772, 2.0, 11.8221, 1.0, 82.476743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.16398e-06, -7.55222e-09, -2.91689e-12, 5.62106e-14),
    24: (0.0, 3.83569e-06, -1.03578e-09, 0.0, 0.0),
    29: (0.0, -1.60868e-05, 8.1636e-09, -3.5502e-11, 7.60058e-14),
}  # fmt: skip


def rows(d5, d15, d23, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (193.3806, 2.0, (1.883, 40.77)),  # 1
        (66.8356, 9.2308, (1.437, 95)),
        (-341.1492, 0.1, None),
        (68.7895, 6.9876, (1.603, 65.47)),
        (-2649.8932, d5, None),  # 5
        (84.7687, 0.15, (1.55389, 38.09)),
        (73.9375, 1.2, (1.83481, 42.72)),
        (16.9482, 6.4297, None),
        (-53.1785, 1.0, (1.816, 46.63)),
        (46.7094, 0.15, None),  # 10
        (30.6392, 5.3788, (1.76182, 26.56)),
        (-48.9688, 1.3969, None),
        (-24.4225, 1.0, (1.816, 46.63)),
        (69.1045, 2.5238, (1.80809, 22.79)),
        (-121.9436, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (66.0818, 3.4359, (1.59282, 68.69)),
        (-50.3712, 0.1, None),
        (59.4265, 2.7806, (1.48749, 70.45)),
        (-108.4787, 0.1, None),  # 20
        (49.6794, 4.1166, (1.48749, 70.45)),
        (-33.8364, 1.0, (1.80809, 22.79)),
        (-167.679, d23, None),
        (-64.8924, 1.0, (1.6935, 53.22)),
        (27.124, 2.1444, (1.76182, 26.56)),  # 25
        (65.8441, 4.7317, None),
        (-25.1485, 1.0, (1.72916, 54.66)),
        (-73.7286, d28, None),
        (-448.3142, 3.9005, (1.58913, 61.18)),
        (-23.6418, 0.1, None),  # 30
        (37.4375, 4.9809, (1.48749, 70.45)),
        (-44.9641, 1.7325, None),
        (-102.6299, 1.0, (1.883, 40.77)),
        (23.1773, 4.5117, (1.54814, 45.79)),
        (-619.0262, d35, None),  # 35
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
