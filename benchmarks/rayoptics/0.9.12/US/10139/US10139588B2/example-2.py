"""US10139588B2/example-2: camera lens, 9 elements, 12.413 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.413 / 1.86
HALF_FIELD = 24.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.77827, 1.0, (1.59551, 39.23)),  # 1
    (9.17144, 2.507, None),
    (27.29638, 2.5, (1.56867, 58.27)),
    (8.34102, 8.947, None),
    (25.34528, 1.884, (1.51742, 52.42)),  # 5
    (15.4358, 5.947, (1.8515, 40.78)),
    (298.60525, 9.791, None),
    (0.0, 1.743, None),  # 8: stop
    (19.69917, 3.205, (1.7725, 49.61)),
    (-296.5616, 0.478, None),  # 10
    (225.71758, 1.0, (1.84666, 23.78)),
    (15.19013, 1.029, None),
    (0.0, 3.939, (1.618, 63.38)),
    (-8.985, 1.0, (1.90366, 31.31)),
    (-17.24294, 0.1, None),  # 15
    (22.82966, 1.751, (1.8515, 40.78)),
    (-765.66939, 13.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 3.934, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 2.1684043e-19, 3.9301997e-06, 8.7377865e-05, -6.6176241e-06, -5.0943696e-06, 6.9328238e-07, 1.7488806e-07, -3.121437e-08, -3.7133691e-09, 7.7030962e-10, 4.9485354e-11, -1.1092209e-11, -4.0371898e-13, 9.2373403e-14, 1.8439339e-15, -4.0977508e-16, -3.6104083e-18, 7.4376616e-19),
    4: (0.0, 5.5511151e-18, -4.7889738e-04, 6.5524495e-04, -2.9927732e-04, 3.3153527e-05, 1.781744e-05, -5.6183226e-06, -1.2258912e-07, 2.3116373e-07, -1.4152861e-08, -4.658052e-09, 4.7372935e-10, 5.0721667e-11, -6.5759931e-12, -2.8688608e-13, 4.3608396e-14, 6.6222751e-16, -1.1337985e-16),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
