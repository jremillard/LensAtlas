"""US9575296B2/example-2: zoom lens, 9 elements, 2.64 to 6.13 mm, f/1.24 to 1.79. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.64, 1.24, 48.65, 17.45, 3.77, 2.93),
    2: (4.04, 1.44, 36.62, 8.31, 2.32, 4.37),
    3: (6.13, 1.79, 26.08, 3.65, 0.15, 6.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.82666, -3.71954e-04, -5.91269e-06, 2.16802e-07, -1.31069e-08),
    10: (-67.0555, 1.07505e-04, 4.77452e-06, -2.35776e-08, -2.80096e-09),
    15: (0.0, -4.49192e-04, -1.19662e-05, 5.93493e-09, -1.15904e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.997, 1.0, (2.001, 29.1)),  # 1
        (7.524, 6.23, None),
        (-21.024, 0.7, (1.6968, 55.5)),
        (35.907, 1.23, None),
        (33.508, 0.7, (1.83481, 42.7)),  # 5
        (19.3, 2.7, (1.94595, 18)),
        (-577.343, d7, None),
        (0.0, d8, None),  # 8: stop
        (9.887, 2.82, (1.55332, 71.7)),
        (-57.903, 0.15, None),  # 10
        (12.063, 4.3, (1.43387, 95.1)),
        (-9.369, 0.15, None),
        (42.105, 0.6, (1.80518, 25.4)),
        (7.286, 0.85, None),
        (9.899, 3.2, (1.85135, 40.1)),  # 15
        (-6.282, 0.7, (1.71736, 29.5)),
        (11.959, d17, None),
        (0.0, 2.0, (1.52, 61.4)),
        (0.0, 0.5, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
