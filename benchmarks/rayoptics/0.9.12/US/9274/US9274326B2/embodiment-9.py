"""US9274326B2/embodiment-9: zoom lens, 9 elements, 3.34 to 15.559 mm, f/3.06 to 7.17. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d19
    1: (3.3396, 3.05669, 70.4003, 11.7783, 2.7343, 1.7544, 0.513846),
    2: (7.2086, 4.29141, 30.3275, 3.8537, 5.2233, 3.1038, 0.518706),
    3: (15.5586, 7.17124, 14.8526, 0.5, 15.0671, 1.2, 0.460939),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -4.56617e-03, 3.3167e-04, -1.3972e-05, 2.8968e-07, -2.20732e-09, 0.0, 0.0),
    4: (0.0, -5.0394e-03, 3.84671e-04, -1.66594e-05, 2.59018e-07, 0.0, 0.0, 0.0),
    5: (0.0, -7.41635e-04, 8.95148e-05, -9.37771e-06, 4.97634e-07, -2.23696e-08, 8.1529e-10, -1.33199e-11),
    6: (0.0, -1.01145e-03, 9.54127e-05, -1.07452e-05, 4.91533e-07, -8.38432e-09, 0.0, 0.0),
    11: (0.0, -1.59441e-02, -7.56365e-04, -5.2585e-04, 1.05299e-04, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -1.46982e-02, -1.13171e-03, -4.51063e-04, 1.22256e-04, 0.0, 0.0, 0.0),
    16: (0.0, 1.11848e-02, -7.33191e-04, 1.70486e-05, -1.74139e-07, 0.0, 0.0, 0.0),
    17: (0.0, 1.69848e-02, -1.01313e-03, 9.2244e-06, 3.85349e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.3219, 0.3, (1.883, 40.8)),  # 1
        (6.6694, 3.0, None),
        (12.8316, 0.3, (1.8047, 41)),
        (5.2387, 0.8777, None),
        (7.7845, 1.6671, (2.102, 16.8)),  # 5
        (12.1612, d6, None),
        (0.0, -0.2, None),  # 7: stop
        (3.7911, 2.8442, (1.59282, 68.6)),
        (-6.6405, 0.4, (2.00272, 19.3)),
        (-13.0846, 0.3378, None),  # 10
        (3.8226, 0.6, (1.52996, 55.8)),
        (2.652, d12, None),
        (-18.9652, 0.6, (1.74993, 45.4)),
        (-34.865, 1.0064, (1.62041, 60.3)),
        (-11.521, d15, None),  # 15
        (-7.0556, 0.5936, (1.52996, 55.8)),
        (-5.394, 0.31, None),
        (0.0, 0.6, (1.5168, 64.2)),
        (0.0, d19, None),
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
