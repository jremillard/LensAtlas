"""US8023199B2/example-5: zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.49, 3.5, 46.965, 18.08, 2.43, 2.78),
    2: (9.9, 4.97, None, 5.87, 6.31, 4.3),
    3: (21.56, 6.0, None, 1.5, 19.81, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.65723e-04, -6.75729e-06, 3.00586e-08, 0.0),
    2: (-3.135, 1.50232e-03, -4.04704e-06, -3.75924e-07, 2.652e-09),
    6: (-0.152, -2.70882e-04, 3.16426e-05, -5.34649e-06, 7.546e-07),
    7: (0.0, -2.97122e-04, 4.7356e-05, -4.89964e-06, 1.14175e-06),
    11: (0.0, -1.68514e-03, 3.50142e-05, 5.59533e-06, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.169, 0.7, (1.85135, 40.1)),  # 1
        (6.38, 1.8, None),
        (11.481, 1.9, (2.0017, 20.6)),
        (36.652, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.519, 2.0, (1.76802, 49.24)),
        (-387.323, 0.1, None),
        (6.944, 1.75, (1.65838, 59.27)),
        (-8.0, 0.6, (1.90366, 31.32)),
        (3.722, 0.6, None),  # 10
        (6.018, 1.1, (1.54975, 48.94)),
        (15.865, d12, None),
        (50.0, 1.8, (1.85135, 40.1)),
        (-30.573, d14, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 15
        (0.0, 0.4, None),
        (0.0, 0.4, (1.517, 64.2)),
        (0.0, 0.36, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
