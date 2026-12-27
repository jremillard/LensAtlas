"""US12326546B2/example-2: wide-angle lens, 14 elements, 16.783 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 16.783 / 1.88
HALF_FIELD = 52.193

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.843, 5.7211, (1.6, 42.5)),  # 1
    (91.9564, 2.0698, None),
    (44.4694, 1.0, (2.001, 29.1)),
    (13.6355, 5.5303, None),
    (25.2832, 1.0, (1.59282, 68.6)),  # 5
    (15.0521, 4.4138, None),
    (68.243, 1.0, (1.437, 95.1)),
    (27.0668, 3.4423, None),
    (1022.6551, 9.1252, (2.001, 29.1)),
    (-30.429, 2.6271, None),  # 10
    (-11.0311, 2.5587, (1.58699, 59.5)),
    (-16.5763, 3.368, None),
    (0.0, 3.5901, None),  # 13: stop
    (38.5424, 5.8745, (1.59282, 68.6)),
    (-38.6003, 1.614, None),  # 15
    (36.0489, 1.0, (1.91082, 35.2)),
    (13.7201, 0.01, (1.56732, 42.8)),
    (13.7201, 7.2573, (1.55032, 75.5)),
    (-186.9828, 2.6754, None),
    (158.4555, 4.5496, (1.55332, 71.7)),  # 20
    (-28.2645, 1.9091, None),
    (-40.8969, 2.8496, (1.80998, 40.9)),
    (312.7381, 6.6243, None),
    (63.045, 8.9169, (1.59282, 68.6)),
    (-26.2804, 0.3668, None),  # 25
    (-53.9077, 3.0232, (2.00069, 25.5)),
    (100.8489, 12.383283, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.581264, 2.78852e-04, -8.15421e-07, 2.8852e-09, 0.0),
    12: (0.0853914, 2.30186e-04, -4.48622e-07, 7.92008e-10, 4.32486e-12),
    20: (0.0, 2.97924e-05, -2.50285e-07, 8.33583e-10, 5.40636e-13),
    21: (0.0, 5.83074e-05, -5.702e-07, 3.1808e-09, -7.9045e-12),
    22: (-0.75483, 1.68171e-04, -8.58948e-07, 3.60406e-09, -9.50933e-12),
    23: (1.0, 1.69256e-04, -3.36321e-07, 6.04185e-10, -4.185e-12),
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
