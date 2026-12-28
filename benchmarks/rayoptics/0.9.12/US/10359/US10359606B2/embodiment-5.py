"""US10359606B2/embodiment-5: camera lens, 7 elements, 15.768 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 15.768 / 1.4
HALF_FIELD = 25.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.006, None),  # 1: stop
    (6.623069803, 4.431, (1.565, 58)),
    (-1149.927673, 0.05, None),
    (9.052405475, 0.598, (1.661, 20.4)),
    (5.056289251, 0.644, None),  # 5
    (5.101625621, 0.461, (1.565, 58)),
    (4.680607052, 1.223, None),
    (6.60492247, 0.908, (1.514, 56.8)),
    (7.473464219, 1.606, None),
    (175.3482865, 1.053, (1.583, 30.2)),  # 10
    (-19.92015517, 1.323, None),
    (51.42816828, 2.193, (1.661, 20.4)),
    (-11.2753669, 0.312, None),
    (-5.538332938, 0.662, (1.583, 30.2)),
    (42.90385452, 0.1, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 2.235, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1004667, 2.763284e-06, -9.436319e-07, 7.01184e-08, -1.459276e-09),
    3: (50.0, 1.136226e-04, -3.162127e-06, 7.352234e-08, 2.161122e-10),
    4: (-7.862352, -9.941759e-04, 1.2685e-05, 8.519317e-07, -1.57131e-08),
    5: (0.1846433, -2.769078e-03, 1.603876e-05, -4.37839e-07, 2.559813e-08),
    6: (-0.002248921, -3.186859e-03, -3.380528e-05, 7.537201e-07, 9.623212e-08),
    7: (-0.08811608, -4.132631e-03, 1.943385e-06, 1.431848e-06, 3.978727e-08),
    8: (-1.155967, -9.78103e-04, -3.096365e-05, 5.683907e-07, 2.196053e-08),
    9: (-1.046906, -9.624904e-04, -4.535146e-05, 8.336764e-07, -2.805849e-08),
    10: (50.0, -1.315187e-03, 3.00077e-06, -1.792908e-06, 9.823424e-08),
    11: (12.64509, -2.160447e-03, 6.304523e-05, -2.453654e-06, 1.090221e-07),
    12: (-50.0, -2.690504e-03, -4.575391e-05, -8.947604e-08, -6.898419e-08),
    13: (1.886986, 3.399276e-04, -3.788293e-05, -1.746756e-07, 1.632127e-08),
    14: (-2.410413, 8.437972e-04, 4.129129e-06, -7.844956e-08, -5.181672e-09),
    15: (13.80577, -8.381687e-04, 6.032284e-06, 6.795819e-08, -3.675863e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
