"""Wide projection zoom with an intermediate image, 4.13 to 4.41 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 43
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d49, d57
    1: (65.478, 2.0, 3.9943, 2.0, 1.0),
    2: (58.3613, 9.1167, 3.3873, 2.6069, 1.0),
    3: (52.3679, 15.1101, 2.8249, 3.1694, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 7.11661e-06, -6.88598e-08, 5.23999e-12, 0.0),
    8: (-0.763267, 1.43837e-05, -1.11045e-07, -6.89881e-10, 1.61737e-12),
    19: (0.0, 1.15445e-05, -6.92582e-08, -4.01121e-11, 2.77038e-13),
    20: (0.0, 2.69193e-05, 4.33014e-09, -1.28701e-10, 4.32979e-13),
    29: (0.0, 7.30983e-05, -1.10938e-07, 4.73473e-11, 0.0),
    30: (0.0, 2.43552e-05, -8.49789e-08, 3.1528e-11, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d49, d57):
    """Surfaces 1 to 57: radius (0 is flat), thickness, index."""
    return [
        (75.624, 4.5, 1.91082),  # 1
        (45.6374, 16.8494, None),
        (145.2821, 4.9047, 1.8907),
        (292.3694, 1.2, None),
        (74.5775, 2.5, 1.78753),  # 5
        (23.638, 3.1788, None),
        (23.0144, 3.2, 1.80835),
        (11.8538, 11.9373, None),
        (25.6432, 6.9405, 1.70937),
        (3994.7049, 2.4589, None),  # 10
        (-45.2733, 15.968, 1.618),
        (-64.8853, 0.2, None),
        (39.471, 7.777, 1.497),
        (-21.7877, 1.9414, None),
        (-20.8551, 1.0, 1.86966),  # 15
        (107.4985, 0.2825, None),
        (123.1767, 9.5149, 1.497),
        (-24.2057, 0.2, None),
        (-32.082, 4.4928, 1.68948),
        (-21.6345, 16.6389, None),  # 20
        (-91.8247, 10.42, 1.497),
        (-40.9352, 0.2, None),
        (145.4024, 11.5555, 1.92286),
        (-114.0289, 0.2, None),
        (42.4984, 8.7376, 1.92286),  # 25
        (84.8104, 15.8014, None),
        (-76.9525, 2.0, 1.80809),
        (54.1607, 1.299, None),
        (-77.3837, 3.0, 1.68948),
        (25.8842, 37.2829, None),  # 30
        (-83.7059, 11.6308, 1.83481),
        (-41.0491, d32, None),
        (298.2605, 5.3632, 1.8061),
        (-124.2136, 28.6571, None),
        (-34.9683, 1.5, 1.73519),  # 35
        (56.2989, 3.4545, None),
        (73.9303, 7.0403, 1.55032),
        (-30.5921, d38, None),
        (26.781, 4.2995, 1.5927),
        (81.9206, 0.2, None),  # 40
        (25.8949, 1.5, 1.55954),
        (17.5264, 4.4908, None),
        (0.0, 17.3697, None),
        (-25.5502, 1.0, 1.738),
        (114.3184, 1.6006, None),  # 45
        (141.7899, 8.4099, 1.437),
        (-27.113, d47, None),
        (53.9947, 7.7502, 1.497),
        (-48.3467, d49, None),
        (34.1452, 1.5, 1.738),  # 50
        (22.4885, 3.6559, None),
        (25.9459, 8.2233, 1.437),
        (-524.175, 12.7, None),
        (0.0, 25.0, 1.58913),
        (0.0, 1.0, None),  # 55
        (0.0, 3.0, 1.50847),
        (0.0, d57, None),  # 57
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
