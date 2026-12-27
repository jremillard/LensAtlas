"""US9513472B2/embodiment-4: zoom lens, 17 elements, 4.64 to 129.927 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27, d31
    1: (4.6397, 2.90018, 41.3696, 0.5, 39.3966, 1.7355, 4.9809, 1.7456, 0.862411),
    2: (24.5522, 2.90046, None, 29.1093, 8.5764, 11.6609, 1.9993, 1.4268, 0.864419),
    3: (129.9269, 2.90047, None, 47.319, 0.5, 1.997, 26.1179, 1.2243, 0.82478),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 1.54891e-05, 4.32295e-07, -1.7016e-09, -9.56497e-13, 8.30852e-15, 0.0),
    8: (0.0, 2.4434e-05, 5.67445e-07, -9.23392e-10, 1.16767e-10, -4.52816e-13, 0.0),
    16: (0.0, 1.70477e-05, -1.56759e-06, 1.21695e-07, -3.46611e-09, 4.2087e-11, -1.53813e-16),
    17: (0.0, 2.51373e-05, -2.94271e-06, 2.17038e-07, -6.26625e-09, 7.24108e-11, -5.87135e-16),
    22: (0.0, -1.21862e-04, -5.87339e-07, 5.29754e-08, -1.07619e-09, 0.0, 0.0),
    23: (0.0, 5.39483e-05, -5.86702e-07, 5.65871e-08, -1.1772e-09, 0.0, 0.0),
    26: (0.0, -2.48433e-04, 7.62607e-06, 1.60117e-07, 4.66949e-09, 0.0, 0.0),
    27: (0.0, 1.03431e-03, 2.39928e-06, 1.50495e-07, 1.23473e-08, 0.0, 0.0),
    28: (0.0, 2.90825e-03, -6.79142e-05, 2.28889e-06, -3.41163e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.7781, 1.4, (1.84666, 23.8)),  # 1
        (51.7484, 0.01, (1.56732, 42.8)),
        (51.7484, 9.6788, (1.497, 81.6)),
        (-774.0815, 0.15, None),
        (40.6749, 4.9651, (1.59282, 68.6)),  # 5
        (93.8466, d6, None),
        (1000.0, 0.7, (1.805, 41)),
        (18.102, 6.9791, None),
        (-31.2522, 0.65, (1.7725, 49.6)),
        (11.5473, 0.01, (1.56732, 42.8)),  # 10
        (11.5473, 5.7406, (1.92286, 20.9)),
        (-43.316, 0.9644, None),
        (-23.5802, 0.55, (1.84666, 23.8)),
        (63.1773, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (15.4547, 2.9204, (1.58332, 59.1)),
        (-736.3948, 0.5, None),
        (14.366, 4.2, (1.48749, 70.4)),
        (-13.9246, 0.01, (1.56732, 42.8)),
        (-13.9246, 0.8, (1.64769, 33.8)),  # 20
        (14.7644, 2.9, None),
        (13.3766, 3.48, (1.51776, 69.9)),
        (-25.0, d23, None),
        (-309.473, 0.5, (1.497, 81.6)),
        (16.3303, d25, None),  # 25
        (16.1268, 3.3, (1.5441, 56.1)),
        (-8.5925, d27, None),
        (-8.6068, 1.09, (1.5441, 56.1)),
        (21.3588, 1.0, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 30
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
