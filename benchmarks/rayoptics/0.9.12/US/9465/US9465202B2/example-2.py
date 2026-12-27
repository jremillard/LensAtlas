"""US9465202B2/example-2: wide-angle lens, 10 elements, 12.42 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 12.42 / 2.88
HALF_FIELD = 49.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.679, 1.28, (1.62041, 60.3)),  # 1
    (21.755, 6.18, None),
    (41.937, 2.5, (1.55332, 71.7)),
    (6.257, 6.3, None),
    (19.215, 7.16, (1.83481, 42.7)),  # 5
    (-139.995, 4.0, (1.84666, 23.8)),
    (536.465, 3.5, None),
    (0.0, 4.0, None),  # 8: stop
    (67.404, 0.8, (1.51742, 52.4)),
    (10.317, 3.06, (1.497, 81.5)),  # 10
    (50.345, 0.15, None),
    (15.569, 4.11, (1.59522, 67.7)),
    (-31.758, 1.67, None),
    (-52.044, 3.18, (1.58312, 59.4)),
    (-17.033, 0.78, None),  # 15
    (-22.999, 1.05, (1.673, 38.1)),
    (16.134, 7.39, (1.497, 81.5)),
    (-19.673, 12.07, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, -0.003198, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.3098156e-04, -7.9684527e-05, 7.4148043e-07, 2.6442388e-07, -2.5981708e-09, -3.8647193e-10, -1.0143574e-11, 2.2413755e-14, 1.4040389e-14, 8.1153262e-16, 3.3705352e-17, 1.1986022e-18, 3.8491657e-20, 1.1171501e-21, 2.8284968e-23, 5.6264007e-25, 3.1461307e-27, -4.6068896e-28),
    4: (-1.0, 7.8944138e-04, -7.4165233e-05, 5.5987973e-06, 1.3540696e-07, 6.3708343e-09, -1.5971584e-10, -3.337189e-11, -2.2169599e-12, -1.0562593e-13, -4.230506e-15, -1.5205194e-16, -5.0758195e-18, -1.6063042e-19, -4.88121e-21, -1.4368679e-22, -4.1224244e-24, -1.1579251e-25, -3.1954136e-27),
    14: (-1.0, 8.5435899e-04, -3.5809953e-04, -3.510836e-04, 5.0611688e-04, -2.4268228e-04, 3.8448718e-05, 9.5921388e-06, -4.7789463e-06, 4.4093697e-07, 1.0955242e-07, -2.6889473e-08, 5.1554992e-10, 4.1805549e-10, -4.3160704e-11, -6.5726519e-13, 3.3491667e-13, -1.8401488e-14, 2.8240933e-16),
    15: (-1.0, 1.7560374e-03, -2.1654364e-03, 1.3249362e-03, -2.6243663e-04, -5.0645193e-05, 2.8174416e-05, -8.5230122e-07, -1.1794753e-06, 1.0703219e-07, 3.2734371e-08, -4.431312e-09, -5.5463435e-10, 1.0524469e-10, 4.0137488e-12, -1.3923536e-12, 2.3442922e-14, 7.1987544e-15, -3.4821496e-16),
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
