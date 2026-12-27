"""US8279531B2/table-2: zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.42032, 41.0733, 16.8199, 3.8, 2.8093, 0.36928),
    2: (10.9698, 5.37244, None, 8.0052, 5.5758, 9.8482, 0.372278),
    3: (22.0617, 6.0997, None, 0.9, 13.1619, 9.3673, 0.398591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.49464e-04, -1.58314e-06, 4.17563e-09, -4.79826e-10),
    9: (-0.582917, 1.30605e-04, 1.98173e-08, 9.67527e-08, 9.66103e-10),
    14: (0.0, -1.03877e-03, -5.4019e-06, -9.66942e-07, 0.0),
    16: (0.0, 8.21295e-05, -1.4907e-05, 1.34122e-06, 0.0),
    18: (0.0, 8.39781e-05, -2.02414e-06, -2.87245e-07, 0.0),
    19: (0.0, 4.71514e-04, -1.90431e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.9877, 0.7, (1.8047, 41)),  # 1
        (10.4292, 2.15, None),
        (0.0, 8.7, (1.84666, 23.8)),
        (0.0, 2.2588, None),
        (-6.7395, 0.4, (1.72916, 54.7)),  # 5
        (-156.1185, 1.3569, (1.84666, 23.8)),
        (-13.2992, d7, None),
        (0.0, -0.2, None),  # 8: stop
        (6.9601, 2.3736, (1.51443, 63.3)),
        (-58.4067, 0.4796, None),  # 10
        (10.6045, 2.4111, (1.497, 81.6)),
        (-13.185, 0.4, (1.8061, 33.3)),
        (11.0146, 0.5234, None),
        (14.6387, 1.7254, (1.51443, 63.3)),
        (-13.7059, d15, None),  # 15
        (-21.978, 0.7, (1.60602, 57.4)),
        (7.8367, d17, None),
        (14.9253, 3.192, (1.60602, 57.4)),
        (-15.1979, 3.0, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
