"""US11143852B2/embodiment-9: zoom lens, 13 elements, 17.5 to 27.5 mm, f/2.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d25
    1: (17.5, 2.9001, 52.4786, 16.9527, 1.5, 5.7254, 13.6467),
    2: (22.0, 2.9001, None, 8.2625, 1.9253, 6.1609, 16.8485),
    3: (27.5, 2.9001, None, 1.2, 2.5717, 6.1329, 20.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.3554, 5.63471e-05, -3.26682e-07, 1.00072e-09, -1.17701e-12, -1.88438e-15),
    4: (0.1008, 5.42937e-05, -3.06529e-07, -3.63644e-10, 8.32643e-12, -3.46288e-14),
    9: (0.0, -9.28259e-06, -1.77863e-08, 1.08966e-10, -3.75312e-13, 0.0),
    24: (0.0, -2.38929e-04, 1.22551e-06, -8.20489e-09, 4.12193e-11, -1.28092e-13),
    25: (0.0, -1.94636e-04, 1.35828e-06, -7.50619e-09, 3.21968e-11, -6.85586e-14),
}  # fmt: skip


def rows(d8, d17, d19, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0, 1.8, (1.72916, 54.67)),  # 1
        (17.6846, 3.4244, None),
        (32.7014, 1.7, (1.6935, 53.18)),
        (16.4714, 9.7187, None),
        (-39.4214, 1.0, (1.497, 81.61)),  # 5
        (70.1772, 0.15, None),
        (35.7604, 5.4096, (1.62004, 36.26)),
        (-72.8884, d8, None),
        (40.9225, 0.8, (1.861, 37.1)),
        (17.9883, 4.3722, (1.61772, 49.81)),  # 10
        (-123.5638, 7.9809, None),
        (0.0, 1.0, None),  # 12: stop
        (24.897, 4.7951, (1.53775, 74.7)),
        (-64.3209, 0.15, None),
        (23.9008, 0.8, (1.883, 40.8)),  # 15
        (11.4921, 6.8076, (1.497, 81.61)),
        (-40.4592, d17, None),
        (351.1231, 0.7, (1.48749, 70.24)),
        (15.963, d19, None),
        (32.6679, 5.8277, (1.51823, 58.9)),  # 20
        (-16.2745, 0.15, None),
        (-21.5991, 0.8, (1.734, 51.47)),
        (157.9588, 2.8368, None),
        (-56.5696, 1.3, (1.88202, 37.22)),
        (-223.9375, d25, None),  # 25
        (0.0, 2.5, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
