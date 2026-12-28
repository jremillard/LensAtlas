"""US9798123B2/table-21: zoom lens, 19 elements, 17.5 to 67.89 mm, f/3.5 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d17, d23, d26, d32
    1: (17.5, 3.5, 40.4, 2.482, 14.2, 3.5, 19.749, 38.032034),
    2: (35.17, 4.5, 21.8, 17.752, 5.548, 11.977, 7.381, 51.124872),
    3: (67.89, 5.5, 11.6, 35.452, 1.512, 17.59, 1.5, 64.535831),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 9.587e-06, -2.197e-08, 5.434e-11),
    29: (0.0, -1.816e-05, -1.419e-08, 0.0),
}  # fmt: skip


def rows(d5, d17, d23, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (312.054, 1.7, (1.84666, 23.8)),  # 1
        (83.15, 6.08, (1.72916, 54.7)),
        (3713.464, 0.1, None),
        (51.484, 5.5, (1.816, 46.6)),
        (111.252, d5, None),  # 5
        (57.987, 0.38, (1.52972, 42.7)),
        (57.987, 1.2, (1.741, 52.7)),
        (13.301, 5.8, None),
        (-182.193, 1.1, (1.83481, 42.7)),
        (42.265, 1.41, None),  # 10
        (-131.27, 0.85, (1.83481, 42.7)),
        (39.619, 0.1, None),
        (27.317, 4.79, (1.6727, 32.1)),
        (-45.189, 1.73, None),
        (-19.605, 1.0, (1.804, 46.6)),  # 15
        (157.471, 2.47, (1.84666, 23.8)),
        (-42.405, d17, None),
        (0.0, 1.0, None),  # 18: stop
        (117.956, 2.77, (1.59522, 67.7)),
        (-32.503, 0.1, None),  # 20
        (37.333, 3.45, (1.497, 81.6)),
        (-21.787, 1.0, (1.85026, 32.3)),
        (-45.751, d23, None),
        (-40.509, 2.47, (1.85026, 32.3)),
        (-19.088, 1.0, (1.72916, 54.7)),  # 25
        (231.691, d26, None),
        (35.536, 6.0, (1.53775, 74.7)),
        (-35.784, 0.1, None),
        (728.467, 0.15, (1.52972, 42.7)),
        (728.467, 1.5, (1.85026, 32.3)),  # 30
        (26.26, 5.17, (1.48749, 70.2)),
        (-67.178, d32, None),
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
