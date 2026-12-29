# Two gradient-index meniscus lenses, f/1.8

- lens: US5235464A/comparison-2
- source: US5235464A
- example: Lens compared with Embodiment 2 (FIG. 6)
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 1.8
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: AI

## Description

A standard camera lens (50 mm, f/1.8) made of only two meniscus lenses on either side of the
stop. The glass is not uniform: its index falls with the distance from the axis, so light
bends inside the glass as well as at the surfaces. The patent shows this lens for comparison. It is
well corrected except for color, which the invention then removes with diffractive surfaces.

![FIG. 4 has the shape of these lenses](../figures/fig-1-4.png)

![The plots of this lens are in FIG. 6](../figures/fig-5-6.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index: n(y) = N0 + N1 y² + N2 y⁴ + N3 y⁶, where y is the distance from the axis. It does not
  change along the axis.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 27.78. It is the focal length divided by the F-number, 1.8.
- Half field: 23.4 degrees.
- Wavelengths: 0.5876, 0.6563, 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.1095 | 10.656 | gradient 1 |  |
| 2 | 25.062 | 3.6 | air |  |
| 3 | infinity | 7.0298 | air | stop |
| 4 | -41.0685 | 9.4642 | gradient 2 |  |
| 5 | -45.7069 | 37.009 | air | to the image, not printed |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.72151 | -0.12526E-02 | 0.10905E-05 | -0.43448E-09 |
| 1 | 0.6563 | 1.71436 | -0.12317E-02 | 0.10905E-05 | -0.43448E-09 |
| 1 | 0.4861 | 1.73904 | -0.13013E-02 | 0.10905E-05 | -0.43448E-09 |
| 2 | 0.5876 | 1.72151 | -0.81124E-03 | 0.43705E-07 | 0.40694E-10 |
| 2 | 0.6563 | 1.71436 | -0.79772E-03 | 0.43705E-07 | 0.40694E-10 |
| 2 | 0.4861 | 1.73904 | -0.84279E-03 | 0.43705E-07 | 0.40694E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | d | 50.0 | mm | 0.2 | printed | data of the lens |
| ih | image height of the chief ray, magnitude | 23.4 deg, d | 21.6 | mm | 0.22 | printed | maximum image height |
| focus_F | paraxial focus from the d focus | F | -2.16 | mm | 0.1 | plot | FIG. 6, spherical aberration |
| focus_C | paraxial focus from the d focus | C | 0.98 | mm | 0.1 | plot | FIG. 6, spherical aberration |
| edge_F | focus of the marginal ray from the d paraxial focus | F, edge of the pupil | -3.0 | mm | 0.15 | plot | FIG. 6, spherical aberration |
| edge_C | focus of the marginal ray from the d paraxial focus | C, edge of the pupil | 1.49 | mm | 0.15 | plot | FIG. 6, spherical aberration |
| edge_d | focus of the marginal ray from the d paraxial focus | d, edge of the pupil | 0.0 | mm | 0.1 | plot | FIG. 6, spherical aberration |

## Printed but not compared

- Distortion in FIG. 6 is a straight line at zero, and FIG. 6 gives the field as 24.0 degrees
  while the data say 23.4.
- Astigmatism and lateral color: not read from the plots yet.

## Notes

- In the spherical aberration plot of FIG. 6 the number -2.0 stands at the wrong tick. The scale is
  taken from the right side, where 2.0 is 98 pixels from zero.
- A second AI compared the numbers with the source and found no mistake.
