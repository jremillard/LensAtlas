"""US8988782B2/example-4: zoom lens, 8 elements, 3.69 to 20.85 mm, f/2.88 to 6.08. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.81, 16.64, 0.87, 1.89, 4.22),
    2: (12.04, 4.48, 17.84, 2.37, 8.92, 3.22, 4.45),
    3: (20.85, 6.08, 10.53, 0.6, 10.26, 12.85, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20849.6, -1.36872e-04, 3.58016e-06, -5.57912e-08, 2.37919e-10),
    2: (-1.74447, 9.63363e-04, -1.28242e-05, 3.11214e-07, -6.95945e-09),
    6: (-0.252276, -2.2413e-04, -1.53251e-05, 1.94828e-06, -2.43788e-07),
    7: (26221.5, 4.53235e-04, -6.79749e-06, 9.66736e-07, -2.65055e-07),
    12: (0.126999, -9.26091e-05, -3.15778e-05, 1.44876e-06, -1.26044e-07),
    17: (12.4912, 3.41144e-04, -1.25519e-05, 6.48852e-07, -1.20994e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1153.289, 0.7, (1.85135, 40.1)),  # 1
        (4.688, 2.44, None),
        (10.163, 1.4, (2.14352, 17.8)),
        (18.231, d4, None),
        (0.0, -0.3, None),  # 5
        (6.745, 1.82, (1.83441, 37.3)),
        (-631.314, 0.2, None),
        (7.195, 0.89, (1.497, 81.5)),
        (25.253, 0.4, (1.92286, 20.9)),
        (4.94, 1.02, None),  # 10
        (-26.424, 0.91, (1.55332, 71.7)),
        (-6.003, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (31.422, 0.7, (1.48749, 70.2)),
        (11.445, d15, None),  # 15
        (19.056, 1.58, (1.58313, 59.4)),
        (-27.458, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.15, None),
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
