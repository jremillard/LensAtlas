"""US11573410B2/example-3: zoom lens, 23 elements, 13.99 to 39.97 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d17, d24, d29
    1: (13.99, 2.8, 48.02, 2.09, 28.66, 8.67),
    2: (39.97, 2.8, 21.26, 26.84, 1.2, 11.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.8664e-06, -6.57382e-10, 8.07136e-13, -4.17237e-16, 1.14703e-19),
}  # fmt: skip


def rows(d17, d24, d29):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.409, 2.5, (1.772491, 49.6)),  # 1
        (29.52, 16.93, None),
        (63.802, 2.0, (1.772491, 49.6)),
        (31.287, 18.01, None),
        (-56.871, 2.0, (1.589121, 61.1)),  # 5
        (-559.99, 1.5, None),
        (70.893, 5.61, (1.922851, 18.9)),
        (200.025, 3.93, None),
        (804.203, 7.7, (1.487488, 70.2)),
        (-75.009, 5.45, None),  # 10
        (463.19, 2.0, (1.846651, 23.8)),
        (41.368, 12.0, (1.487488, 70.2)),
        (-175.227, 0.15, None),
        (95.756, 11.57, (1.496996, 81.5)),
        (-56.664, 0.15, None),  # 15
        (47.943, 4.19, (1.772491, 49.6)),
        (110.525, d17, None),
        (447.083, 1.2, (1.754996, 52.3)),
        (22.758, 4.32, None),
        (-117.751, 1.2, (1.496996, 81.5)),  # 20
        (22.853, 4.01, (1.784688, 26.3)),
        (101.016, 4.25, None),
        (-25.396, 1.2, (1.833995, 37.2)),
        (-34.691, d24, None),
        (216.389, 2.74, (1.649995, 65.5)),  # 25
        (-97.018, 0.2, None),
        (62.541, 5.17, (1.496996, 81.5)),
        (-37.393, 1.4, (1.833995, 37.2)),
        (-90.52, d29, None),
        (0.0, 1.42, None),  # 30: stop
        (44.514, 5.87, (1.761814, 26.5)),
        (-57.831, 1.5, (1.720465, 34.7)),
        (37.064, 10.68, None),
        (129.264, 1.5, (1.833995, 37.2)),
        (44.467, 5.52, (1.496996, 81.5)),  # 35
        (-47.21, 5.45, None),
        (38.045, 5.67, (1.496996, 81.5)),
        (-29.137, 1.5, (1.833995, 37.2)),
        (34.796, 5.0, None),
        (42.347, 6.97, (1.487488, 70.2)),  # 40
        (-38.007, 40.01, None),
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
