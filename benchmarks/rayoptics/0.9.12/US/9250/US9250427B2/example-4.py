"""US9250427B2/example-4: zoom lens, 17 elements, 10 to 12.94 mm, f/1.9 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d6, d8, d10, d14, d17, d28, d32
    1: (10.0, 1.9, 1e10, 9.9399, 5.8172, 14.0399, 18.7526, 10.0382, 1.5583, -0.000201),
    2: (13.0, 2.1, 1e10, 9.9399, 5.8172, 3.9434, 26.5845, 1.7247, 12.1364, 0.000341),
    3: (9.98, 1.9, 1300.0, 9.3207, 7.5221, 13.05, 18.7526, 10.0382, 1.5583, -0.000209),
    4: (12.98, 2.1, 1300.0, 9.3207, 7.5221, 2.9534, 26.5845, 1.7247, 12.1364, 0.000384),
    5: (9.94, 1.9, 480.0, 8.2502, 10.3468, 11.4503, 18.7526, 10.0382, 1.5583, -0.000212),
    6: (12.94, 2.1, 480.0, 8.2502, 10.3468, 1.3537, 26.5845, 1.7247, 12.1364, 0.000379),
}

ASPHERES = {  # surface: K, A3, A4, ... A15
    1: (-0.9949739502, 1.6223167e-04, 5.0427551e-05, -2.0244753e-06, 1.1839469e-08, 9.5645446e-10, -1.4248257e-11, -2.3271572e-13, 2.9286313e-15, 9.6045213e-17, -1.1021685e-18, 6.7907082e-23, -8.7632331e-24, -1.2647281e-25),
    2: (-11.158003, 2.1340792e-04, 3.1117648e-05, -1.0654979e-06, 1.9290265e-09, 1.5689719e-10, -2.4539367e-12, 1.5016888e-13, 9.2411215e-17, -9.3750631e-17, 7.1920937e-19, -2.7553411e-22, -2.9342221e-24, 1.4346455e-24),
    18: (0.0, 0.0, 1.915462e-05, 0.0, 6.5379339e-08, 0.0, 9.2570058e-10, 0.0, 2.0138938e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d8, d10, d14, d17, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-39.5959, 5.2952, (1.491, 57.58)),  # 1: stop
        (-66.3992, 9.8642, None),
        (106.1713, 2.0424, (1.63854, 55.38)),
        (20.3398, 11.9747, None),
        (-35.9336, 1.5886, (1.801, 34.97)),  # 5
        (52.1752, d6, None),
        (-185.9193, 2.9653, (1.63854, 55.38)),
        (-66.1914, d8, None),
        (-37.7348, 3.4948, (1.51633, 64.14)),
        (-30.2399, d10, None),  # 10
        (202.4502, 4.8338, (1.7725, 49.6)),
        (-106.174, 1.7474, None),
        (36.9946, 6.0517, (1.744, 44.78)),
        (197.7695, d14, None),
        (-246.7645, 0.991, (1.7725, 49.6)),  # 15
        (20.0666, 3.0258, (1.51633, 64.14)),
        (0.0, d17, None),
        (85.6462, 0.3026, (1.52516, 53.74)),
        (85.6462, 1.7399, (1.58144, 40.75)),
        (36.8979, 1.0515, None),  # 20
        (57.7944, 6.4829, (1.48749, 70.23)),
        (-11.3438, 1.1347, (1.834, 37.16)),
        (-80.3335, 1.0969, None),
        (262.1529, 1.2936, (1.804, 46.58)),
        (33.6193, 5.6961, (1.497, 81.54)),  # 25
        (-33.6193, 0.6657, None),
        (235.7943, 4.8338, (1.497, 81.54)),
        (-29.9424, d28, None),
        (50.962, 4.8262, (1.63854, 55.38)),
        (-76.4314, 10.2848, None),  # 30
        (0.0, 24.4336, (1.51633, 64.14)),
        (0.0, d32, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
