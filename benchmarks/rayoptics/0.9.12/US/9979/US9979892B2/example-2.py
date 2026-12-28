"""US9979892B2/example-2: zoom lens, 24 elements, 10.07 to 116.22 mm, f/1.87 to 1.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d19, d28, d35, d40, d45
    1: (10.07, 1.87, 38.47, 1.3, 157.62, 45.0, 1.84, 1.0),
    2: (63.78, 1.87, 7.15, 98.06, 14.43, 54.46, 22.68, 17.13),
    3: (116.22, 1.85, 3.94, 120.94, 3.81, 56.77, 16.25, 8.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-1.20785, 3.77465e-06, 1.88124e-09, -1.20334e-12, 1.89627e-16),
    30: (0.0, -1.23178e-06, -5.73316e-11, -1.8665e-13, 0.0),
    43: (0.0, 1.10743e-06, 5.8907e-10, 9.5755e-14, 2.88773e-16),
}  # fmt: skip


def rows(d19, d28, d35, d40, d45):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (416.261, 3.8, (1.7725, 49.6)),  # 1
        (134.491, 25.46, None),
        (-604.422, 3.3, (1.713, 53.9)),
        (329.155, 19.17, None),
        (-275.227, 3.2, (1.62588, 35.7)),  # 5
        (174.858, 0.2, None),
        (175.65, 21.24, (1.84666, 23.8)),
        (-490.525, 2.34, None),
        (-4001.058, 15.55, (1.497, 81.5)),
        (-171.876, 0.2, None),  # 10
        (275.86, 23.12, (1.497, 81.5)),
        (-137.665, 3.6, (1.7552, 27.5)),
        (-1443.944, 20.22, None),
        (-3040.709, 9.72, (1.497, 81.5)),
        (-201.805, 0.2, None),  # 15
        (182.049, 8.15, (1.43387, 95.1)),
        (736.717, 0.2, None),
        (114.757, 8.65, (1.43387, 95.1)),
        (300.0, d19, None),
        (93.273, 1.8, (1.7725, 49.6)),  # 20
        (31.289, 12.29, None),
        (-42.71, 1.8, (1.5924, 68.3)),
        (92.388, 0.05, (1.61937, 19.2)),
        (56.59, 9.2, None),
        (-49.131, 2.95, (1.5924, 68.3)),  # 25
        (-78.437, 0.0, None),
        (189.335, 6.36, (1.76182, 26.6)),
        (-76.386, d28, None),
        (0.0, 1.7, None),  # 29: stop
        (92.452, 3.65, (1.497, 81.5)),  # 30
        (995.144, 1.0, None),
        (271.139, 3.86, (1.76182, 26.6)),
        (-183.244, 0.1, None),
        (-713.528, 2.0, (1.7725, 49.6)),
        (106.458, d35, None),  # 35
        (409.851, 6.84, (1.618, 63.3)),
        (-75.559, 0.2, None),
        (-378.018, 2.0, (1.7859, 44.2)),
        (51.614, 10.33, (1.497, 81.5)),
        (-126.505, d40, None),  # 40
        (-316.28, 9.37, (1.497, 81.5)),
        (-37.987, 1.8, (1.7725, 49.6)),
        (-194.516, 0.2, None),
        (79.083, 14.53, (1.43387, 95.1)),
        (-46.42, d45, None),  # 45
        (0.0, 50.0, (1.6968, 55.5)),
        (0.0, 19.0, (1.51633, 64.2)),
        (0.0, 18.92, None),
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
