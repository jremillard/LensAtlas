"""US9625686B2/example-4: zoom lens, 15 elements, 10.3 to 97.01 mm, f/3.5 to 5.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27
    1: (10.3, 3.5, 39.855, 2.328, 19.446, 6.199, 14.183067),
    2: (50.0, 5.2, None, 33.549, 5.642, 3.5, 36.029723),
    3: (97.01, 5.6, None, 45.003, 2.4, 3.615, 42.682452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.55e-05, -9.41e-08, 2.04e-09, -1.22e-12),
    23: (0.0, -4.75e-05, 3.47e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.035, 1.6, (1.995973, 28.75)),  # 1
        (56.255, 5.824, (1.49782, 82.51)),
        (-238.373, 0.1, None),
        (50.086, 4.577, (1.772927, 50.05)),
        (242.611, d5, None),  # 5
        (57.243, 1.2, (1.878662, 37.67)),
        (8.942, 3.645, None),
        (-17.572, 1.2, (1.882997, 40.76)),
        (43.025, 0.1, None),
        (20.98, 3.779, (1.810399, 22.65)),  # 10
        (-15.077, 0.58, None),
        (-11.668, 1.2, (1.882997, 40.76)),
        (-30.843, d13, None),
        (22.438, 2.768, (1.75491, 52.33)),
        (-41.025, 0.5, None),  # 15
        (0.0, 1.6, None),  # 16: stop
        (14.301, 3.206, (1.49782, 82.51)),
        (-21.553, 1.2, (1.970527, 23.71)),
        (96.06, 2.155, None),
        (-149.641, 1.2, (1.882794, 40.61)),  # 20
        (10.106, 2.398, (2.0023, 28.33)),
        (24.619, d22, None),
        (20.677, 3.184, (1.59319, 67.9)),
        (-23.793, 0.1, None),
        (610.6, 3.859, (1.605665, 39.91)),  # 25
        (-8.915, 1.2, (1.890148, 39.59)),
        (-90.902, d27, None),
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
