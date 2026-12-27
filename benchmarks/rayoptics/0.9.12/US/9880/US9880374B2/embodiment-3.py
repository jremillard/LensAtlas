"""US9880374B2/embodiment-3: zoom lens, 18 elements, 71.76 to 196.292 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d7, d14, d24, d33
    1: (71.76, 4.12, 15.982, 2.0, 5.14, 24.808, 2.613, 41.158),
    2: (119.981, 4.12, None, 22.876, 16.148, 13.8, 5.356, 38.414),
    3: (196.292, 4.12, None, 31.45, 28.154, 1.794, 6.125, 37.646),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -8.9608e-06, 4.3602e-10, -1.3596e-10, 6.2852e-13),
    22: (0.0, 4.3555e-06, -1.2195e-09, -1.8571e-10, 8.6257e-13),
}  # fmt: skip


def rows(d5, d7, d14, d24, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (125.386, 2.0, (1.9537, 32.32)),  # 1
        (79.149, 7.818, (1.497, 81.61)),
        (601.791, 0.2, None),
        (86.028, 7.78, (1.437, 95.1)),
        (-2138.421, d5, None),  # 5
        (76.177, 3.0, (1.6727, 32.17)),
        (92.988, d7, None),
        (45.912, 1.2, (1.9108, 35.25)),
        (24.718, 7.954, None),
        (-164.311, 1.2, (1.497, 81.61)),  # 10
        (26.383, 3.464, (1.9212, 23.96)),
        (80.965, 3.234, None),
        (-43.872, 1.2, (1.883, 40.81)),
        (-216.986, d14, None),
        (38.298, 3.829, (2.001, 29.13)),  # 15
        (-2392.431, 2.846, None),
        (0.0, 2.309, None),  # 17: stop
        (28.81, 5.826, (1.5928, 68.62)),
        (-50.541, 1.5, (2.0006, 25.46)),
        (26.515, 3.289, None),  # 20
        (30.151, 4.824, (1.4971, 81.56)),
        (-42.585, 0.2, None),
        (109.437, 1.5, (1.9229, 20.88)),
        (256.491, d24, None),
        (-125.044, 3.812, (1.8467, 23.78)),  # 25
        (-23.647, 1.0, (2.001, 29.13)),
        (37.585, 6.121, None),
        (35.133, 9.058, (1.623, 58.12)),
        (-33.587, 3.958, None),
        (74.529, 3.773, (1.8467, 23.78)),  # 30
        (-53.237, 1.388, None),
        (-29.275, 1.5, (1.7725, 49.62)),
        (29.381, d33, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
