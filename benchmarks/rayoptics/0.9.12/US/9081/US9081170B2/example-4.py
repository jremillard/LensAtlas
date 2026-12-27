"""US9081170B2/example-4: zoom lens, 13 elements, 3.75 to 45 mm, f/1.8 to 3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d22, d25
    1: (3.75, 1.8, 38.81, 0.75, 21.83, 6.76, 1.6, 4.9, 4.55),
    2: (14.07, 2.75, None, 12.73, 7.34, 2.49, 5.87, 5.06, 4.39),
    3: (45.0, 3.0, None, 23.92, 2.25, 1.7, 6.65, 4.77, 4.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.322337, -1.29267e-04, 1.54065e-06, -1.79787e-07),
    13: (-0.189087, -8.84695e-05, 1.78953e-06, -1.40266e-08),
    14: (6.92897, 3.8531e-04, 1.84798e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.679, 0.9, (1.92286, 20.9)),  # 1
        (32.364, 3.42, (1.59282, 68.6)),
        (-1198.75, 0.18, None),
        (26.548, 2.48, (1.7725, 49.6)),
        (72.332, d5, None),  # 5
        (67.196, 0.6, (1.85135, 40.1)),
        (6.488, 3.22, None),
        (-13.939, 0.5, (1.883, 40.8)),
        (25.262, 0.4, None),
        (17.165, 1.62, (2.04731, 15.8)),  # 10
        (-1588.927, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.795, 3.84, (1.55332, 71.7)),
        (-22.937, 1.33, None),
        (49.982, 0.55, (1.76182, 26.5)),  # 15
        (9.853, 0.48, None),
        (12.934, 2.63, (1.59282, 68.6)),
        (-12.837, d18, None),
        (-26.886, 0.97, (1.96245, 17.2)),
        (-13.245, 0.1, None),  # 20
        (-14.627, 0.6, (1.804, 46.6)),
        (11.058, d22, None),
        (10.558, 0.5, (1.96245, 17.2)),
        (6.917, 3.29, (1.7725, 49.6)),
        (-75.991, d25, None),  # 25
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 0.52, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
