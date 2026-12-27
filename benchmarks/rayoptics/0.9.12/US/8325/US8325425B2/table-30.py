"""US8325425B2/table-30: zoom lens, 8 elements, 6.798 to 44.471 mm, f/3.36 to 4.54. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7983, 3.35579, 32.0536, 0.6, 15.2623, 2.5571, 7.2306, 0.500773),
    2: (17.3298, 3.99862, None, 11.6273, 4.7479, 3.4896, 9.7337, 0.529041),
    3: (44.4713, 4.53813, None, 24.8265, 1.45, 12.7618, 2.5063, 0.506608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.16573e-06, 3.73564e-10, 0.0, 0.0),
    4: (0.0, 4.11218e-05, 4.14113e-07, 0.0, 0.0),
    5: (-2.55557, 1.78988e-03, -2.05242e-05, 4.89013e-07, 9.76558e-10),
    9: (-0.457612, 8.64666e-05, 3.31418e-05, -6.94709e-06, 6.20715e-07),
    14: (0.0, 3.07143e-05, 2.65662e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.92026, 0.8, (2.0017, 20.6)),  # 1
        (17.2385, 2.5, (1.8042, 46.5)),
        (91.93466, d3, None),
        (-86.26322, 1.0, (1.85976, 40.6)),
        (5.30963, 1.0957, None),  # 5
        (7.43523, 1.7, (2.0017, 20.6)),
        (14.3527, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.78659, 2.1, (1.77377, 47.2)),
        (10.28002, 0.8, (1.92286, 20.9)),  # 10
        (4.30394, 0.5, None),
        (11.80608, 1.5, (1.8042, 46.5)),
        (-41.97623, d13, None),
        (18.2336, 1.8, (1.8042, 46.5)),
        (449.2061, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
