"""US12742952B2/example-3: zoom lens, 21 elements, 20 to 50 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d13, d20, d22, d25
    1: (20.0, 2.3, 49.24, 1.4, 30.35, 3.3, 24.06),
    2: (35.0, 2.3, 33.54, 34.91, 2.69, 11.76, 9.74),
    3: (50.0, 2.3, 24.89, 51.02, 2.23, 3.29, 2.55),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.76881e-06, -2.44791e-09, 1.83951e-12, -1.10755e-15, 5.10954e-19, -1.59558e-22, 2.42671e-26),
    7: (0.0, -2.08474e-06, 8.21266e-10, -1.63814e-12, 3.04825e-15, -3.44439e-18, 2.15183e-21, -5.63274e-25),
    25: (0.0, 1.6132e-06, 3.36179e-10, -4.84049e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d20, d22, d25):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1500.0, 2.6, (1.788, 47.4)),  # 1
        (32.038, 23.94, None),
        (-89.817, 1.9, (1.76385, 48.5)),
        (89.817, 5.52, None),
        (114.049, 9.28, (1.84666, 23.8)),  # 5
        (-217.713, 3.46, None),
        (121.006, 12.18, (1.53775, 74.7)),
        (-91.236, 6.89, None),
        (1055.0, 2.1, (1.80518, 25.4)),
        (52.458, 10.29, (1.43875, 94.7)),  # 10
        (397.28, 0.2, None),
        (110.081, 15.11, (1.713, 53.9)),
        (-68.928, d13, None),
        (239.083, 1.25, (1.43875, 94.7)),
        (40.835, 5.21, None),  # 15
        (-195.294, 1.25, (1.883, 40.8)),
        (44.18, 4.55, (1.8081, 22.8)),
        (985.952, 4.55, None),
        (-48.671, 1.25, (1.83481, 42.7)),
        (-93.411, d20, None),  # 20
        (-155.198, 1.4, (1.497, 81.5)),
        (907.601, d22, None),
        (0.0, 1.0, None),  # 23: stop
        (67.9, 5.18, (1.79952, 42.2)),
        (-418.024, d25, None),  # 25
        (30.948, 5.57, (1.51633, 64.1)),
        (47.783, 3.5, None),
        (49.767, 1.3, (2.001, 29.1)),
        (25.996, 11.77, (1.43875, 94.7)),
        (-72.593, 0.65, None),  # 30
        (120.105, 9.84, (1.89286, 20.4)),
        (-29.405, 1.3, (2.00069, 25.5)),
        (-245.364, 2.2, None),
        (107.162, 1.2, (2.00069, 25.5)),
        (24.048, 6.94, (1.48749, 70.2)),  # 35
        (77.451, 2.1, None),
        (34.72, 6.49, (1.48749, 70.2)),
        (103.366, 20.0, None),
        (0.0, 2.8, (1.51633, 64.1)),
        (0.0, 27.2, None),  # 40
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
