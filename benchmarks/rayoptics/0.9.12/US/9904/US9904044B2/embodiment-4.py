"""US9904044B2/embodiment-4: zoom lens, 14 elements, 16.5 to 50 mm, f/3.26 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d9, d11, d17, d19, d25
    1: (16.5, 3.26, 41.89, 36.41, 1.49, 1.96, 11.55, 0.99, 49.438581),
    2: (35.0, 3.58, 22.92, 8.5, 7.21, 24.15, 8.42, 4.13, 49.448716),
    3: (50.0, 4.0, 16.49, 4.13, 1.5, 34.23, 4.61, 7.93, 49.452969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.99107, 7.33965e-06, -4.16481e-09, 6.68382e-12, -5.59885e-15, 2.9087e-18),
    10: (0.0, -4.67248e-06, 4.6501e-09, -4.88533e-11, 1.99102e-13, -3.03795e-16),
    18: (0.0, 1.67124e-06, 7.12145e-09, -7.61635e-11, 9.72722e-13, -4.78927e-15),
}  # fmt: skip


def rows(d6, d9, d11, d17, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (158.682, 2.7, (1.48749, 70.23)),  # 1
        (21.477, 23.52, None),
        (-65.332, 1.5, (1.729157, 54.68)),
        (116.976, 3.57, None),
        (111.421, 5.23, (1.696797, 55.53)),  # 5
        (-332.807, d6, None),
        (67.228, 6.45, (1.618, 63.33)),
        (-38.833, 1.35, (1.8, 29.84)),
        (-121.222, d9, None),
        (68.223, 5.44, (1.496999, 81.54)),  # 10
        (-49.716, d11, None),
        (0.0, 1.67, None),  # 12: stop
        (-80.222, 0.8, (1.729157, 54.68)),
        (19.087, 2.46, (1.808095, 22.76)),
        (120.749, 4.52, None),  # 15
        (-26.029, 0.8, (1.804, 46.58)),
        (403.345, d17, None),
        (82.237, 6.17, (1.496999, 81.54)),
        (-25.255, d19, None),
        (550.937, 5.26, (1.59522, 67.74)),  # 20
        (-22.821, 0.9, (1.95375, 32.32)),
        (-45.694, 0.38, None),
        (70.482, 5.99, (1.496999, 81.54)),
        (-25.12, 0.9, (1.882997, 40.76)),
        (-69.445, d25, None),  # 25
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
