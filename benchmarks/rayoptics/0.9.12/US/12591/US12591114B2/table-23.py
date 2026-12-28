"""US12591114B2/table-23: camera lens, 7 elements, 14.435 mm, f/1.645. RayOptics 0.9.12.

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
EPD = 14.435 / 1.645
HALF_FIELD = 15.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-21.0378, 2.0356, (1.63, 35.71)),  # 1
    (90.359, 1.3, None),
    (39.6428, 4.0336, (1.68, 31.09)),
    (-81.6552, 0.3124, None),
    (0.0, 0.303, None),  # 5: stop
    (13.3886, 5.0337, (1.44, 95.1)),
    (-13.3886, 0.1, None),
    (12.1937, 2.5963, (1.59, 61.25)),
    (72.4279, 0.9, (1.69, 31.16)),
    (9.732, 4.0157, (1.69, 53.35)),  # 10
    (10.9907, 1.7947, None),
    (-96.0347, 2.9347, (1.68, 31.09)),
    (18.6062, 1.0, None),
    (0.0, 0.55, (1.52, 64.21)),
    (0.0, 1.599, None),  # 15
    (0.0, 0.5, (1.52, 64.21)),
    (0.0, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-21.4, -1.433e-04, -6.2796e-06, 9.1669e-08, -2.5156e-11, -6.3307e-11, 6.2426e-13, 3.601e-14),
    4: (90.3151, -4.0975e-05, -3.5927e-06, 1.3933e-07, -2.9167e-09, 4.8797e-11, -8.5504e-13, 2.4389e-14),
    12: (90.6595, -1.927e-03, 2.9788e-05, -6.1005e-06, 3.0942e-07, 9.8562e-09, -1.4336e-09, 2.8091e-11),
    13: (9.4064, -1.1456e-03, -1.7175e-05, 5.2293e-06, -5.1668e-07, 2.5392e-08, -4.9374e-10, -6.3824e-13),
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
# From surface 13, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
