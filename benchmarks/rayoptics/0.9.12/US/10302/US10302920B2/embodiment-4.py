"""Camera lens for visible and infrared light, 6 elements, 3.494 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 1.94111

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0001631296, -1.544068e-07, 0.0),
    2: (0.0, -0.0005562694, -9.346227e-10, -3.849725e-17),
    3: (0.0, -0.000417167, 1.821172e-05, -4.532436e-07),
    4: (0.0, 0.001620696, -1.242134e-05, 1.397579e-05),
    6: (0.0, 0.001021772, -0.0001492844, 1.119642e-05),
    7: (0.0, 0.000579822, 2.459098e-05, 5.600989e-07),
    8: (0.0, -0.001141554, 2.801288e-05, -2.012977e-07),
    9: (0.0, 0.0007890995, -1.653208e-05, 7.993127e-07),
    10: (0.0, 0.001764937, -2.579581e-05, -3.217421e-07),
    11: (0.0, 0.0005240971, -2.63067e-05, 2.372252e-06),
    12: (0.0, -0.00159447, 0.0001114888, -3.65426e-07),
    13: (0.0, -0.0005248986, 8.623637e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.83874974, 2.0, 1.702),  # 1
    (5.093998161, 4.604, None),
    (-62.47132045, 9.008, 2.002),
    (-51.49724991, 0.2, None),
    (0.0, 0.525, None),  # 5
    (-8.49338434, 3.782, 1.497),
    (-4.219891859, 0.2, None),
    (14.73946027, 4.956, 1.497),
    (-6.43052881, 0.2, None),
    (-80.76094682, 4.449, 1.497),  # 10
    (-6.067266679, 0.101, None),
    (-6.432499639, 2.0, 2.002),
    (-161.8418547, 0.975, None),
    (0.0, 1.2, 1.517),
    (0.0, 0.8, None),  # 15
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=80.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
