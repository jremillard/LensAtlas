"""US12326546B2/example-4: wide-angle lens, 14 elements, 20.09 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 20.09 / 1.88
HALF_FIELD = 47.1128

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (272.7766, 2.276, (1.95375, 32.3)),  # 1
    (1000.0, 0.3, None),
    (41.7835, 1.2, (1.87071, 40.7)),
    (16.8022, 5.4796, None),
    (27.3378, 1.0, (1.59282, 68.6)),  # 5
    (18.7064, 5.8718, None),
    (425.5662, 1.0, (1.497, 81.6)),
    (27.1462, 3.5, None),
    (43.0352, 7.0, (2.00069, 25.5)),
    (-672.9666, 5.0134, None),  # 10
    (-25.8414, 2.7908, (1.80998, 40.9)),
    (-40.0903, 2.3013, None),
    (0.0, 3.1846, None),  # 13: stop
    (-455.7271, 5.8703, (1.59282, 68.6)),
    (-22.0574, 0.5, None),  # 15
    (27.2269, 1.0, (2.001, 29.1)),
    (19.941, 0.01, (1.56732, 42.8)),
    (19.941, 9.764, (1.497, 81.6)),
    (-32.9859, 0.5, None),
    (67.5662, 1.0, (1.90366, 31.3)),  # 20
    (21.1224, 5.4089, None),
    (26.5359, 5.3086, (1.772, 50)),
    (60.5037, 2.0967, None),
    (-269.0762, 2.5, (1.80998, 40.9)),
    (1030.7929, 5.8655, None),  # 25
    (134.9112, 4.0, (1.497, 81.6)),
    (219.1237, 18.469707, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (1.0, 1.10368e-04, -1.04634e-07, -1.61096e-09, 5.71498e-12),
    12: (-0.679439, 1.10227e-04, 1.00898e-09, -1.8281e-09, 4.75696e-12),
    22: (0.0, 7.12261e-06, -4.38761e-09, -7.1265e-11, 1.28777e-12),
    23: (0.0, 9.88357e-06, -6.79134e-08, 4.46782e-10, 8.97688e-13),
    24: (0.0, 1.13963e-04, -2.45687e-07, 1.09709e-09, -2.30038e-12),
    25: (0.0, 1.23599e-04, -8.43234e-08, 6.91081e-10, -1.83371e-12),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
