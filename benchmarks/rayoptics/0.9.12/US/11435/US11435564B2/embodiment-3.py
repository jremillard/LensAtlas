"""US11435564B2/embodiment-3: zoom lens, 24 elements, 20.6 to 35 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d16, d24, d27, d30
    1: (20.6, 2.9, 46.4, 1.0, 16.38, 0.52, 12.32),
    2: (27.0, 2.9, 38.71, 12.53, 4.53, 4.84, 8.33),
    3: (35.0, 2.9, 31.72, 21.93, 2.0, 1.3, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.92142e-06, -1.42944e-09, 1.03765e-12, -4.26574e-16, 2.95516e-19, -9.69561e-23, 1.48551e-26),
    8: (0.0, 9.39991e-07, -1.37546e-09, -1.78506e-12, 3.11513e-15, -3.24608e-18, 0.0, 0.0),
    29: (0.0, -4.58249e-06, -1.68643e-09, 6.24194e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d16, d24, d27, d30):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (114.337, 2.4, (1.76385, 48.5)),  # 1
        (26.688, 18.47, None),
        (-85.846, 1.65, (1.76385, 48.5)),
        (37.734, 4.09, None),
        (54.557, 8.67, (1.85478, 24.8)),  # 5
        (-365.99, 1.5, None),
        (418.901, 7.75, (1.53775, 74.7)),
        (-81.706, 4.06, None),
        (-2459.081, 1.5, (1.8, 29.8)),
        (34.772, 11.56, (1.497, 81.5)),  # 10
        (-186.863, 0.27, None),
        (52.482, 2.0, (1.834, 37.2)),
        (30.253, 9.7, (1.58913, 61.1)),
        (121.982, 0.2, None),
        (83.784, 9.35, (1.76385, 48.5)),  # 15
        (-66.086, d16, None),
        (124.244, 1.1, (1.83481, 42.7)),
        (24.292, 4.63, None),
        (-71.221, 1.0, (1.497, 81.5)),
        (71.659, 0.2, None),  # 20
        (38.178, 3.63, (2.001, 29.1)),
        (-291.866, 2.69, None),
        (-49.564, 1.0, (1.76385, 48.5)),
        (181.291, d24, None),
        (-427.91, 1.0, (1.8919, 37.1)),  # 25
        (185.647, 1.41, (1.7552, 27.5)),
        (3156.972, d27, None),
        (0.0, 1.0, None),  # 28: stop
        (43.34, 4.96, (1.76385, 48.5)),
        (5154.56, d30, None),  # 30
        (90.473, 5.3, (1.76385, 48.5)),
        (-68.543, 4.36, None),
        (46.966, 5.51, (1.51742, 52.4)),
        (-54.746, 1.2, (2.00069, 25.5)),
        (30.251, 3.75, None),  # 35
        (25.649, 8.56, (1.59522, 67.7)),
        (-46.29, 0.54, None),
        (-121.617, 1.2, (2.00069, 25.5)),
        (21.562, 7.81, (1.92286, 18.9)),
        (-95.265, 3.58, None),  # 40
        (-45.578, 7.1, (1.497, 81.5)),
        (-15.623, 1.1, (2.0033, 28.3)),
        (-41.472, 30.08, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
