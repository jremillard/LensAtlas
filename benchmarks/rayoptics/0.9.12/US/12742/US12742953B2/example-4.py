"""US12742953B2/example-4: zoom lens, 16 elements, 203 to 776 mm, f/6.43 to 9.18. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d17, d20, d24, d27
    1: (203.0, 6.43, 6.08, 27.42, 45.45, 59.88, 25.74, 28.13, 37.0),
    2: (389.29, 6.96, 3.18, 103.19, 39.63, 58.99, 13.62, 29.92, 54.05),
    3: (776.0, 9.18, 1.6, 133.06, 4.42, 60.55, 3.0, 30.55, 97.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 2.4535e-07, -4.04728e-11, 1.59426e-14),
}  # fmt: skip


def rows(d5, d8, d17, d20, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (186.469, 9.88, (1.48749, 70.2)),  # 1
        (-726.912, 39.2, None),
        (177.233, 10.76, (1.497, 81.5)),
        (-193.647, 2.7, (1.6134, 44.3)),
        (242.431, d5, None),  # 5
        (-142.676, 2.27, (1.84666, 23.8)),
        (-63.835, 0.8, (1.7725, 49.6)),
        (109.425, d8, None),
        (61.333, 7.63, (1.497, 81.5)),
        (-92.115, 0.55, None),  # 10
        (1476.984, 1.35, (1.7725, 49.6)),
        (34.399, 5.97, (1.54072, 47.2)),
        (-351.449, 0.45, None),
        (108.611, 5.56, (1.51823, 58.9)),
        (-45.439, 1.3, (1.7725, 49.6)),  # 15
        (-921.975, 6.06, None),
        (0.0, d17, None),  # 17: stop
        (68.543, 1.3, (2.00069, 25.5)),
        (34.997, 4.2, (1.6134, 44.3)),
        (-76.767, d20, None),  # 20
        (-37.068, 1.34, (1.51742, 52.4)),
        (-35.632, 0.15, None),
        (117.721, 0.9, (1.59522, 67.7)),
        (29.286, d24, None),
        (-43.555, 1.3, (1.497, 81.5)),  # 25
        (43.555, 5.02, (1.72047, 34.7)),
        (-318.157, d27, None),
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
