"""LensLibrary/Yan2017: fisheye zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
WAVES = (0.4861327, D, 0.6562725)
POSITIONS = [(2.8, 24.985, 38.0), (3.0, 17.3, 40.791), (3.5, 2.009, 50.463)]  # F-number, d8, d20

A3 = [0.0, -2.772e-06, 1.76e-08, -1.188e-10, 3.339e-13, -4.16e-16]  # starts with r^2
A12 = [0.0, -2.944e-05, -6.658e-08, 2.457e-10]
G = {
    name: Material(name, "schott")
    for name in ("N-LAK34", "N-PSK53A", "SF6", "N-LASF45", "N-SSK8", "N-LAK10", "N-BK10",
                 "N-LASF44", "SF2", "N-PK52A")
}  # fmt: skip


def rows(d8, d20):
    """(radius, thickness, material, conic and coefficients or None) for surfaces 1 to 20."""
    return [
        (97.0, 5.0, "air", None),
        (92.031, 2.237, G["N-LAK34"], None),
        (17.647, 22.819, "air", (-0.183, A3)),
        (-43.924, 1.999, G["N-PSK53A"], None),
        (25.754, 6.788, G["SF6"], None),
        (245.219, 4.811, "air", None),
        (-23.732, 8.001, G["N-LASF45"], None),
        (-34.205, d8, "air", None),
        (21.396, 2.0, G["N-SSK8"], None),
        (40.422, 5.122, "air", None),
        (INF, 0.964, "air", None),  # stop
        (175.333, 0.976, G["N-LAK10"], (0.0, A12)),
        (43.311, 0.0, "air", None),
        (29.529, 7.749, G["N-BK10"], None),
        (-10.137, 0.999, G["N-LASF44"], None),
        (-41.349, 2.504, G["SF2"], None),
        (-13.753, 0.0, "air", None),
        (-147.83, 3.0, G["N-PK52A"], None),
        (-16.121, 2.0, G["SF6"], None),
        (-36.9, d20, "air", None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(f_number, d8, d20):
    lens = Optic("LensLibrary/Yan2017")
    lens.surfaces.add(index=0, thickness=INF)
    table = rows(d8, d20)
    for i, (radius, thickness, material, shape) in enumerate(table, start=1):
        extra = {}
        if shape:
            extra = {"surface_type": "even_asphere", "conic": shape[0], "coefficients": shape[1]}
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            is_stop=i == 11, **extra,
        )  # fmt: skip
    lens.surfaces.add(index=len(table) + 1)
    lens.wavelengths.add(D, is_primary=True)
    lens.set_aperture("EPD", 1.0)
    lens.set_aperture("EPD", abs(value(lens.paraxial.f2())) / f_number)
    lens.fields.set_type("angle")
    # Optiland rejects a field of exactly 90 deg (singular tangent): 1e-4 deg short of it
    lens.fields.add(y=0)
    lens.fields.add(y=89.9999)
    lens.ray_tracer.set_aiming("robust")
    return lens


out = {}
for number, (f_number, d8, d20) in enumerate(POSITIONS, start=1):
    lens = build(f_number, d8, d20)
    y, u = lens.paraxial.marginal_ray()
    out[f"f_{number}"] = abs(value(lens.paraxial.f2()))
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    out[f"ih_{number}"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
out["zemax_f"] = out["f_1"]
out["zemax_bf"] = out["bf_1"]
print(json.dumps(out))
