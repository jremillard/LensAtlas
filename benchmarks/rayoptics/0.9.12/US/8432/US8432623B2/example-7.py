"""US8432623B2/example-7: zoom lens, 9 elements, 4.49 to 25.9 mm, f/3.2 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16, d18
    1: (4.49, 3.2, 45.515, 21.55, 0.79, 2.92, 2.0),
    2: (11.5, 5.23, 17.7, 5.9, 3.1, 8.4, 2.39),
    3: (25.9, 6.0, 8.025, 0.75, 12.93, 15.57, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.5147e-04, -3.25497e-06, 7.3068e-09, 0.0),
    2: (-1.885, 3.00354e-04, 1.10845e-05, -9.85947e-08, -1.23962e-09),
    3: (0.0, -2.52283e-04, 2.36083e-06, 1.29035e-08, 0.0),
    4: (0.0, -7.59241e-05, -5.7273e-07, 1.06666e-08, 0.0),
    5: (0.0, -5.39083e-04, -9.86756e-06, 3.68451e-07, 0.0),
    7: (0.0, -1.36352e-04, -5.62108e-06, 4.58369e-07, 0.0),
    18: (0.0, 6.44682e-04, -1.59264e-05, 5.12936e-07, -9.03081e-09),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-26.329, 0.7, (1.85135, 40.1)),  # 1
        (6.96, 2.11, None),
        (12.021, 1.9, (2.0017, 20.64)),
        (40.952, d4, None),
        (21.546, 1.4, (1.51823, 58.9)),  # 5
        (-183.546, 1.0, (1.497, 81.54)),
        (-80.587, 0.1, None),
        (9.967, 2.5, (1.497, 81.54)),
        (-12.102, 0.1, None),
        (0.0, 0.0, None),  # 10: stop
        (6.46, 1.9, (1.78339, 43.13)),
        (234.538, 0.55, (2.0033, 28.27)),
        (4.331, 1.65, None),
        (0.0, d14, None),
        (980.0, 0.7, (1.51633, 64.14)),  # 15
        (-498.41, d16, None),
        (-60.001, 1.7, (1.85135, 40.1)),
        (-10.778, d18, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
