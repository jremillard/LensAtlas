"""US7177094B2/example-6: zoom lens, 9 elements, 6.013 to 14.495 mm, f/2.84 to 4.34. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.0125, 2.8398, 32.6, 13.97559, 1.39898, 6.84047),
    2: (9.32862, 3.5522, 21.6, 7.36589, 9.08823, 5.77938),
    3: (14.49489, 4.3431, 13.9, 1.49906, 6.32194, 14.39408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.1045e-04, -2.1149e-05, 6.3248e-07, -6.3667e-08),
    10: (0.0, -2.8497e-04, -3.916e-06, -4.1489e-07, 0.0),
    17: (0.0, -1.5883e-04, -2.4464e-06, 4.8112e-08, 0.0),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.8001, 1.2, (1.7859, 44.2)),  # 1
        (8.2437, 2.9, None),
        (0.0, 12.5, (1.7859, 44.2)),
        (0.0, 0.3, None),
        (46.5308, 0.9, (1.58313, 59.38)),  # 5
        (5.1472, 0.44, None),
        (7.0137, 1.9, (1.834, 37.16)),
        (19.5923, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (5.4144, 2.5, (1.7432, 49.34)),  # 10
        (11.0, 0.7, (1.84666, 23.78)),
        (4.9373, 0.8, None),
        (16.3823, 1.5, (1.72916, 54.68)),
        (-27.0398, d14, None),
        (9.6711, 1.4, (1.48749, 70.23)),  # 15
        (12.8264, d16, None),
        (40.2313, 2.1, (1.7432, 49.34)),
        (-11.0, 0.8, (1.84666, 23.78)),
        (-29.7083, 0.66, None),
        (0.0, 1.44, (1.54771, 62.84)),  # 20
        (0.0, 0.8, None),
        (0.0, 0.6, (1.51633, 64.14)),
        (0.0, 1.3602, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
