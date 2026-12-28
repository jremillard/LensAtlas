"""US7177094B2/example-12: zoom lens, 9 elements, 3.257 to 9.747 mm, f/2.52 to 4.3. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (3.25717, 2.5244, 32.7, 9.37157, 1.10006, 3.67578),
    2: (5.63806, 3.3633, 19.4, 4.85881, 8.11201, 1.18818),
    3: (9.74723, 4.2965, 11.3, 0.89899, 1.30017, 11.94819),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -7.636e-05, -3.2706e-05, 4.2217e-07),
    10: (0.0, -9.5407e-04, -1.7864e-05, -3.9103e-06),
    19: (0.0, 2.5017e-05, 5.7463e-04, -6.4941e-05),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.6487, 0.7, (1.7725, 49.6)),  # 1
        (4.881, 1.55, None),
        (0.0, 6.8, (1.7725, 49.6)),
        (0.0, 0.15, None),
        (-170.6138, 0.7, (1.7725, 49.6)),  # 5
        (6.6934, 0.5, None),
        (6.6793, 1.25, (1.84666, 23.78)),
        (13.3262, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (3.9559, 1.8, (1.7432, 49.34)),  # 10
        (9.5, 0.7, (1.84666, 23.78)),
        (3.5668, 0.5, None),
        (7.5793, 1.65, (1.72916, 54.68)),
        (-14.4945, d14, None),
        (9.1093, 1.0, (1.48749, 70.23)),  # 15
        (13.6404, d16, None),
        (146.0359, 0.7, (1.84666, 23.78)),
        (9.0, 1.45, (1.7432, 49.34)),
        (-22.2698, 0.7, None),
        (0.0, 0.6, (1.51633, 64.14)),  # 20
        (0.0, 1.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
