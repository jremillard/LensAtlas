"""US9086560B2/example-4: zoom lens, 15 elements, 15.71 to 23.59 mm, f/2.09 to 2.34. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d11, d16, d20, d25, d31
    1: (15.71, 2.09, 39.7, 41.15, 2.01, 1.5, 4.62, 1.0, 7.112659),
    2: (19.44, 2.22, 33.9, 20.33, 8.23, 5.01, 4.7, 12.0, 7.015351),
    3: (23.59, 2.34, 29.0, 5.0, 9.1, 9.14, 3.48, 23.56, 6.901043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.46642e-06, -5.68504e-09, 6.27502e-12, -4.07337e-15, 1.54366e-18),
    3: (0.0, -5.42242e-06, 5.41037e-09, -1.21441e-12, -6.57542e-15, 6.9751e-18),
}  # fmt: skip


def rows(d9, d11, d16, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (487.289, 3.0, (1.51633, 64.1)),  # 1
        (53.083, 13.56, None),
        (180.128, 3.0, (1.772499, 49.6)),
        (28.487, 15.67, None),
        (-35.121, 1.8, (1.496999, 81.5)),  # 5
        (94.929, 5.75, None),
        (176.927, 1.9, (1.92286, 18.9)),
        (86.983, 8.6, (1.720467, 34.7)),
        (-49.721, d9, None),
        (86.153, 3.3, (1.548141, 45.8)),  # 10
        (681.902, d11, None),
        (78.901, 4.1, (1.698947, 30.1)),
        (-325.809, 23.95, None),
        (-169.695, 4.7, (1.51633, 64.1)),
        (-22.591, 4.9, (1.882997, 40.8)),  # 15
        (-33.429, d16, None),
        (0.0, 0.6, None),  # 17: stop
        (-77.986, 1.1, (1.850259, 32.3)),
        (23.542, 5.9, (1.51633, 64.1)),
        (-40.72, d20, None),  # 20
        (-21.824, 1.3, (1.850259, 32.3)),
        (100.083, 6.9, (1.51633, 64.1)),
        (-27.766, 1.71, None),
        (226.799, 10.5, (1.43875, 94.9)),
        (-28.98, d25, None),  # 25
        (77.314, 5.3, (1.808095, 22.8)),
        (-302.74, 2.75, None),
        (0.0, 30.02, (1.51633, 64.1)),
        (0.0, 7.82, (1.51633, 64.1)),
        (0.0, 19.5, (1.805182, 25.4)),  # 30
        (0.0, d31, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
