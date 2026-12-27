"""US7173770B2/data-3: zoom lens, 6 elements, 24.83 to 100.01 mm, f/5.58 to 12.91. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11, d13
    1: (24.83, 5.58, 28.94, 1.53, 2.25, 12.51, 6.679556),
    2: (49.88, 8.46, None, 4.51, 3.44, 6.96, 27.154534),
    3: (100.01, 12.91, None, 10.62, 4.22, 3.5, 60.87053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.8546e-05, 9.9824e-07, 2.4247e-08, -1.4068e-10),
    11: (0.0, 7.5903e-05, 5.8299e-07, -1.5682e-08, 3.0052e-10),
    12: (0.0, 7.0522e-05, 5.484e-07, -4.5184e-09, 2.3416e-11),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-21.256, 1.0, (1.68893, 31.07)),  # 1
        (-50.557, 0.2, None),
        (21.8, 2.46, (1.48749, 70.23)),
        (-33.759, d4, None),
        (0.0, d5, None),  # 5: stop
        (-9.679, 1.0, (1.72916, 54.68)),
        (-95.617, 0.2, None),
        (46.686, 3.0, (1.51742, 52.43)),
        (-17.418, 0.2, None),
        (116.948, 3.5, (1.58913, 61.28)),  # 10
        (-10.916, d11, None),
        (-13.337, 1.5, (1.7432, 49.34)),
        (114.203, d13, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
