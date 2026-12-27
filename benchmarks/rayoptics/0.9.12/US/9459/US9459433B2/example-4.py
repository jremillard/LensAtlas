"""US9459433B2/example-4: zoom lens, 16 elements, 40.81 to 147 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22, d24
    1: (40.81, 2.88, 15.43, 2.56328, 53.22784, 2.5, 17.30858, 3.06837),
    2: (77.27, 2.88, None, 30.41889, 25.3723, 4.62391, 14.85531, 3.39767),
    3: (147.0, 2.88, None, 53.87892, 1.91217, 3.89046, 16.1946, 2.79195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.1251e-06, -3.8756e-10, 5.5927e-11, -1.4099e-13),
    14: (0.0, 1.0047e-05, -3.039e-10, 5.4533e-11, -1.3296e-13),
    22: (-0.0326, -2.5854e-06, 2.4119e-09, -7.1028e-11, 1.4991e-13),
    25: (-0.7171, 7.9298e-07, -2.8322e-09, 2.5344e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.0268, 2.6, (1.7847, 26.29)),  # 1
        (86.6508, 7.76, (1.497, 81.61)),
        (-321.6069, 0.15, None),
        (96.8154, 5.26, (1.43875, 94.93)),
        (624.2467, d5, None),  # 5
        (-227.2066, 3.37, (1.8081, 22.76)),
        (-59.4074, 1.6, (1.48749, 70.23)),
        (30.8341, 2.75, (1.8, 29.84)),
        (39.2048, 4.99, None),
        (-49.6375, 1.5, (1.83481, 42.73)),  # 10
        (458.1191, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (39.4392, 5.76, (1.497, 81.61)),
        (-87.6954, 7.98, None),
        (70.3121, 1.5, (1.84666, 23.78)),  # 15
        (32.8253, 6.58, (1.59282, 68.63)),
        (-51.5148, 0.15, None),
        (129.4168, 3.1, (1.497, 81.61)),
        (-94.067, d19, None),
        (789.7458, 2.0, (1.92286, 18.9)),  # 20
        (-86.5458, 1.0, (1.7432, 49.29)),
        (21.6608, d22, None),
        (-356.0768, 1.0, (1.62004, 36.26)),
        (28.8, d24, None),
        (31.6086, 9.58, (1.8061, 40.88)),  # 25
        (-24.0, 1.3, (1.64769, 33.79)),
        (0.0, 26.0632, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
