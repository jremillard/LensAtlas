"""US9250426B2/example-2: zoom lens, 17 elements, 4.28 to 168.87 mm, f/1.65 to 5.6. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d28
    1: (4.28, 1.65, 35.05, 0.69, 29.25, 8.06, 3.78),
    2: (63.65, 5.13, 2.7, 26.25, 3.68, 2.56, 9.28),
    3: (168.87, 5.6, 1.02, 29.74, 0.2, 11.23, 0.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -4.05207e-05, -2.89504e-07, 1.24205e-09, -1.81816e-11),
    19: (0.0, 9.6947e-06, -1.98038e-07, 0.0, 0.0),
    24: (0.0, -1.08769e-04, 4.01759e-07, -2.93577e-08, 6.4799e-10),
}  # fmt: skip


def rows(d7, d15, d23, d28):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.743, 1.3, (1.85478, 24.8)),  # 1
        (39.039, 5.31, (1.497, 81.5)),
        (1082.905, 0.1, None),
        (41.036, 3.37, (1.497, 81.5)),
        (155.293, 0.1, None),  # 5
        (28.575, 3.23, (1.57595, 73.2)),
        (70.577, d7, None),
        (107.817, 0.45, (2.001, 29.1)),
        (6.284, 2.86, None),
        (-17.096, 1.38, (1.9626, 17.2)),  # 10
        (-9.005, 0.4, (1.99702, 30.2)),
        (38.879, 0.1, None),
        (17.364, 2.08, (1.95906, 17.5)),
        (-21.471, 0.4, (1.99947, 29.7)),
        (64286.794, d15, None),  # 15
        (0.0, 0.8, None),
        (0.0, 1.5, None),  # 17: stop
        (15.571, 2.97, (1.6935, 53.2)),
        (-1612.945, 0.1, None),
        (25.01, 1.94, (1.53826, 75.9)),  # 20
        (357.658, 0.1, None),
        (30.103, 0.6, (1.98074, 21.8)),
        (18.142, d23, None),
        (28.511, 1.31, (1.55332, 71.7)),
        (-105.864, 0.1, None),  # 25
        (17.838, 0.5, (1.95906, 17.5)),
        (12.863, 2.69, (1.497, 81.5)),
        (-25.752, d28, None),
        (-20.696, 0.5, (1.97085, 33.1)),
        (9.557, 2.24, None),  # 30
        (16.48, 1.74, (1.71139, 29.5)),
        (-14.202, 0.5, None),
        (0.0, 2.2, (1.516, 64.2)),
        (0.0, 3.89, None),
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
